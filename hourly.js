// Boxy's hourly refresh: one script that does all the thinking for the small scheduled run (and the nightly one).
// It reads the files that Claude saved from Edvin's sheets, calendar and the widget, and writes a new data.json for the
// Today's Brief widget: Boxy's inbox clock (from the Log, through boxy.js), today's timeline and the check-ins Boxy still wants.
// It also keeps Boxy's ntfy notifications in line with the day. Usage:
//   node hourly.js --data data.json --log log.json --plan plan.json --settings settings.json [--cal cal.json] [--work work.json] --out out.json [--zone Europe/Zurich] [--now ISO] [--no-ntfy]
// Each input may be the raw tool result Claude saved (JSON with "values", "events" or "items", possibly wrapped in "content" or "payload").
"use strict";
const fs = require("fs"), path = require("path"), { execFileSync } = require("child_process");
const BOXY = require(path.join(__dirname, "boxy.js"));

const args = {}; for (let i = 2; i < process.argv.length; i++) { const k = process.argv[i]; if (k.startsWith("--")) { const v = process.argv[i + 1]; if (v == null || v.startsWith("--")) args[k.slice(2)] = true; else { args[k.slice(2)] = v; i++; } } }
const zone = args.zone || "Europe/Zurich", now = args.now ? Date.parse(args.now) : Date.now();

// ---------- reading what Claude saved ----------
function parse(file) {
  if (!file || file === true || !fs.existsSync(file)) return null;
  let t = fs.readFileSync(file, "utf8").trim();
  // a tool result may be text with the JSON inside it
  const first = t.search(/[\[{]/); if (first > 0) t = t.slice(first);
  let j; try { j = JSON.parse(t); } catch (e) { return null; }
  return unwrap(j);
}
function unwrap(j, depth = 0) {
  if (depth > 6 || j == null) return j;
  if (typeof j === "string") { const s = j.trim(); if (/^[\[{]/.test(s)) { try { return unwrap(JSON.parse(s), depth + 1); } catch (e) {} } return j; }
  if (Array.isArray(j)) {
    // MCP content blocks: [{type:"text", text:"{...}"}]
    if (j.length && j.every(x => x && x.type === "text" && typeof x.text === "string")) return unwrap(j.map(x => x.text).join(""), depth + 1);
    return j;
  }
  if (j.values || j.events || j.items || j.at || j.inbox) return j;
  for (const k of ["payload", "content", "result", "structuredContent", "text", "data"]) if (j[k] != null) { const u = unwrap(j[k], depth + 1); if (u && typeof u === "object") return u; }
  return j;
}
const rowsOf = j => (j && Array.isArray(j.values) ? j.values : Array.isArray(j) ? j : []);
const eventsOf = j => (j && (j.events || j.items)) || (Array.isArray(j) ? j : []);

// ---------- time in Edvin's zone ----------
const fmt = new Intl.DateTimeFormat("en-CA", { timeZone: zone, year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit", hourCycle: "h23" });
const local = ms => { const p = {}; for (const { type, value } of fmt.formatToParts(new Date(ms))) p[type] = value; return { date: `${p.year}-${p.month}-${p.day}`, min: +p.hour * 60 + +p.minute }; };
const today = local(now).date, nowMin = local(now).min;
const pad = n => String(n).padStart(2, "0"), hm = m => pad(Math.floor(m / 60)) + ":" + pad(m % 60);
const toMin = s => { const m = /^(\d{1,2}):(\d{2})/.exec(String(s || "").trim()); return m ? +m[1] * 60 + +m[2] : null; };
// unix seconds of a local date and minute
function epoch(date, min) {
  const [y, mo, d] = date.split("-").map(Number);
  let t = Date.UTC(y, mo - 1, d, Math.floor(min / 60), min % 60);
  for (let i = 0; i < 3; i++) { const l = local(t); const diff = (Date.UTC(...l.date.split("-").map((v, k) => k === 1 ? v - 1 : +v), Math.floor(l.min / 60), l.min % 60) - Date.UTC(y, mo - 1, d, Math.floor(min / 60), min % 60)); if (!diff) break; t -= diff; }
  return Math.floor(t / 1000);
}
const rule = (r, k) => ((String(r[12] || "").match(new RegExp("(?:^|;)" + k + ":([^;]*)")) || [])[1] || "").trim();
const hasRule = (r, k) => new RegExp("(?:^|;)" + k + "(?:;|:|$)").test(String(r[12] || ""));

// ---------- inputs ----------
const data = parse(args.data) || {};
const logRows = rowsOf(parse(args.log));
const plan = rowsOf(parse(args.plan)).slice(1);
const settings = rowsOf(parse(args.settings));
const cal = eventsOf(parse(args.cal)), work = eventsOf(parse(args.work));
const setting = k => { const r = settings.find(r => String(r[0] || "").trim() === k); return r ? String(r[1] || "").trim() : ""; };

// ---------- Boxy's inbox clock ----------
const iso = t => (t == null ? "" : new Date(t).toISOString().replace(/\.\d{3}Z$/, "Z"));
let boxSt = null, burnedOut = [];
if (logRows.length > 1) {
  const rows = logRows.slice(1);
  const { st, burned } = BOXY.fromLog(rows, now, zone);
  boxSt = st; burnedOut = burned;
  const iso2 = t => (t == null ? "" : new Date(t).toISOString().replace(/\.\d{3}Z$/, "Z"));
  const days = [...new Set(rows.filter(r => String(r[1] || "").trim().toLowerCase() === "process").map(r => String(r[0]).slice(0, 10)))].sort();
  const done = days[days.length - 1] || "2000-01-01";
  // streak: days in a row ending on the last clear; vacation days and days a cigar saved don't break it
  const saved = new Set(burned.map(t => local(t).date)), set = new Set(days);
  const away = st.away ? [local(st.away[0]).date, local(st.away[1]).date] : null;
  let streak = 0;
  if (days.length) for (let d = done, guard = 0; guard < 400; guard++) {
    if (set.has(d)) streak++; else if (!(saved.has(d) || (away && d >= away[0] && d <= away[1]))) break;
    const [y, m, dd] = d.split("-").map(Number); d = new Date(Date.UTC(y, m - 1, dd - 1)).toISOString().slice(0, 10);
  }
  data.inbox = { done, at: iso(st.at) || "2000-01-01T00:00:00Z", away: st.away && st.away[1] > now ? iso(st.away[0]) + "/" + iso(st.away[1]) : "", lit: iso(st.lit), cigars: st.cigars, revived: !!st.revived, streak };
}

// ---------- today's timeline: the plan, with the calendar winning where it changed ----------
const SYNCED = new Set(["action", "errand", "routine", "home"]);
const evTime = ev => { const a = ev && ev.start && ev.start.dateTime && local(Date.parse(ev.start.dateTime)), z = ev && ev.end && ev.end.dateTime && local(Date.parse(ev.end.dateTime)); return a && a.date === today ? { s: a.min, e: z && z.date === today ? z.min : Math.min(a.min + 60, 24 * 60) } : null; };
const calById = new Map(cal.filter(e => e && e.id).map(e => [e.id, e]));
const blocks = [], seenEv = new Set(), moved = [];
for (const r of plan) {
  const date = String(r[0] || "").slice(0, 10), kind = String(r[3] || "").trim().toLowerCase(), title = String(r[4] || "").trim();
  if (date !== today || !title || kind === "wx" || kind === "bench") continue;
  let s = toMin(r[1]), e = toMin(r[2]); if (s == null) continue; if (e == null || e <= s) e = s + (+r[7] || 30);
  const ev = String(r[14] || "").trim();
  if (ev) { seenEv.add(ev); const c = calById.get(ev); if (c && c.status !== "cancelled") { const t = evTime(c); if (t && (t.s !== s || t.e !== e) && SYNCED.has(kind)) { moved.push({ ev, title, s: t.s, kind }); s = t.s; e = t.e; } } else if (cal.length && SYNCED.has(kind) && !c) continue; }
  blocks.push({ s, e, t: title, n: rule(r, "nick"), k: kind, b: rule(r, "box") ? rule(r, "boxname") || "Box" : "", bx: rule(r, "box"), ev, row: r, rowNo: plan.indexOf(r) + 2 });
}
// his own new events since the night (and work meetings), not in the plan yet
const add = (ev, workCal) => {
  if (!ev || ev.status === "cancelled" || seenEv.has(ev.id) || /boxy:/.test(ev.description || "")) return;
  const t = evTime(ev); if (!t) return;
  if (workCal && ev.transparency === "transparent") return;
  const tent = /tentative/i.test(ev.summary || ""); if (workCal && tent && t.e - t.s >= 240) return;
  const title = workCal && /^(busy|tentative|free)?$/i.test((ev.summary || "").trim()) ? (tent ? "Maybe a meeting" : "Work meeting") : (ev.summary || "Busy");
  if (blocks.some(b => b.k === "event" && b.t === title && b.s === t.s)) return;
  blocks.push({ s: t.s, e: t.e, t: title, k: "event", b: "", bx: "", ev: ev.id });
};
cal.forEach(e => add(e, false)); work.forEach(e => add(e, true));
// twins from an earlier sync (same thing twice at the same time): keep one, the routine first
for (let i = blocks.length - 1; i >= 0; i--) {
  const b = blocks[i], twin = blocks.findIndex((x, j) => j !== i && x.s === b.s && (x.t === b.t || (/^inbox$/i.test(x.t) && /^inbox$/i.test(b.t))));
  if (twin >= 0 && (b.k !== "routine" || blocks[twin].k === "routine") && twin < i + 1e9) { if (blocks[twin].k === "routine" && b.k !== "routine" || twin < i) blocks.splice(i, 1); }
}
blocks.sort((a, b) => a.s - b.s || b.e - a.e);
// what he already ticked off today ("done: <title>" check-ins), and what he said he missed
const todayChecks = logRows.filter(r => String(r[1]) === "checkin" && String(r[0]).slice(0, 10) === today).map(r => String(r[3] || ""));
const doneToday = new Set(todayChecks.filter(c => /^done: /.test(c)).map(c => c.slice(6)));
const saidAny = new Set(todayChecks.map(c => c.replace(/^\w+: /, "")));
const saidMissed = new Set(todayChecks.filter(c => /^missed: /.test(c)).map(c => c.slice(8)));

// ---------- housekeeping: rearrange what was missed ----------
// Missed: he said so in a check-in, or it ended 90+ minutes ago and he said nothing at all. Boxy moves it (a box as a whole)
// to the next free slot today, from 15 minutes from now until 22:00, clear of events, the commute, his other blocks, and
// of work unless it is a phone or anywhere thing. No room today: it goes to the bench, and the nightly run places it again.
// Routines with no room stay where they are (the nightly run balances them over the week). Only Boxy's own blocks move.
const MOVE_GRACE = 90, moves = [];
if (!args["no-moves"]) {
  const unitsAll = [], seenU = new Set();
  for (const b of blocks) {
    if (!b.row || !SYNCED.has(b.k)) continue;
    const key = b.bx || "r" + b.rowNo; if (seenU.has(key)) continue; seenU.add(key);
    const mem = b.bx ? blocks.filter(x => x.bx === b.bx) : [b];
    unitsAll.push({ mem, s: Math.min(...mem.map(x => x.s)), e: Math.max(...mem.map(x => x.e)), at: rule(b.row, "at"), routine: b.k === "routine" });
  }
  const missed = unitsAll.filter(u => u.mem.some(x => !doneToday.has(x.t)) && u.e <= nowMin && (u.mem.some(x => saidMissed.has(x.t)) || (u.e + MOVE_GRACE <= nowMin && u.mem.every(x => !saidAny.has(x.t)))))
    .filter(u => !u.mem.some(x => /(^|;)routine:inbox(;|$)/i.test(x.row[12] || ""))).slice(0, 3);
  const placed = new Set();
  const taken = () => blocks.filter(b => (placed.has(b) || !missed.some(u => u.mem.includes(b))) && b.e > nowMin && b.k !== "bench");
  const free = (s0, e0, phoneOk) => taken().every(b => {
    if (b.k === "wake" || (b.k === "work" && phoneOk)) return true;
    return b.e <= s0 || e0 <= b.s;
  });
  for (const u of missed) {
    const dur = u.e - u.s, phoneOk = /^(phone|anywhere)$/.test(u.at);
    let slotAt = null;
    for (let t = Math.ceil((nowMin + 15) / 5) * 5; t + dur <= 22 * 60; t += 5) if (free(t, t + dur, phoneOk)) { slotAt = t; break; }
    if (slotAt == null && u.routine) continue;
    u.mem.forEach(x => placed.add(x));
    const shift = slotAt == null ? null : slotAt - u.s;
    for (const x of u.mem) {
      const c = x.ev ? calById.get(x.ev) : null, boxyEv = !!(c && /boxy:/.test(c.description || ""));
      if (shift == null) {
        const rules = String(x.row[12] || ""), withKind = /(^|;)kind:/.test(rules) ? rules : (rules ? rules + ";" : "") + "kind:" + x.k;
        moves.push({ row: x.rowNo, title: x.t, to: "bench", ev: boxyEv ? x.ev : "", rules: withKind });
        x.k = "bench";
      } else {
        x.s += shift; x.e += shift;
        moves.push({ row: x.rowNo, title: x.t, to: "slot", s: hm(x.s), e: hm(x.e), ev: boxyEv ? x.ev : "" });
        if (x.ev) moved.push({ ev: x.ev, title: x.t, s: x.s, kind: x.k });
      }
    }
  }
  for (let i = blocks.length - 1; i >= 0; i--) if (blocks[i].k === "bench") blocks.splice(i, 1);
  blocks.sort((a, b) => a.s - b.s || b.e - a.e);
}
// what Claude writes for each move: the sheet rows, then Boxy's calendar events (the run applies them as they are)
const writes = moves.map(m => m.to === "bench"
  ? { range: `Untitled!B${m.row}:D${m.row}`, values: [["", "", "bench"]], note: { range: `Untitled!I${m.row}`, values: [["Missed today, Boxy benched it at " + hm(nowMin)]] }, rules: { range: `Untitled!M${m.row}`, values: [[m.rules]] }, cal: m.ev ? { op: "delete", eventId: m.ev } : null, clearEvent: m.ev ? `Untitled!O${m.row}` : null }
  : { range: `Untitled!B${m.row}:C${m.row}`, values: [[m.s, m.e]], note: { range: `Untitled!I${m.row}`, values: [["Missed, Boxy moved it at " + hm(nowMin)]] }, cal: m.ev ? { op: "update", eventId: m.ev, startTime: `${today}T${m.s}:00`, endTime: `${today}T${m.e}:00` } : null, clearEvent: null });
if (moves.length) data.note = { t: moves.length === 1 ? (moves[0].to === "bench" ? `Benched ${moves[0].title}.` : `Moved ${moves[0].title} to ${moves[0].s}.`) : `Moved ${moves.length} missed things.`, until: iso(now + 3600000) };
else if (data.note && Date.parse(data.note.until || "") < now) delete data.note;
// the widget shows the short name ("nick" in Rules) where the nightly run gave one; d marks what is done
data.plan = blocks.slice(0, 30).map(b => ({ s: hm(b.s), e: hm(Math.min(b.e, 24 * 60 - 1)), t: (b.n || b.t).slice(0, 60), k: b.k, b: b.b.slice(0, 30), d: doneToday.has(b.t) }));
data.plan_date = today;

// ---------- check-ins Boxy still wants (answered ones are "checkin" rows in today's Log) ----------
const said = saidAny;
const asks = [], seenBx = new Set();
for (const b of blocks) {
  if (!b.row || /(^|;)routine:inbox(;|$)/i.test(b.row[12] || "")) continue;
  if (b.bx) {
    if (seenBx.has(b.bx)) continue; seenBx.add(b.bx);
    const m = blocks.filter(x => x.bx === b.bx); if (m.every(x => said.has(x.t))) continue;
    asks.push({ t: "📦 " + b.b, e: hm(Math.max(...m.map(x => x.e))) });
  } else if ((b.k === "action" || b.k === "routine") && !said.has(b.t)) asks.push({ t: (b.n || b.t).slice(0, 50), e: hm(b.e) });
}
data.asks = asks.slice(0, 12);
// housekeeping: drop what he already ticked off today from focus, the list and tomorrow's deadlines
if (Array.isArray(data.focus)) data.focus = data.focus.filter(f => !doneToday.has(f.title));
if (Array.isArray(data.items)) data.items = data.items.filter(f => !(f && doneToday.has(f.title)));
if (Array.isArray(data.due)) data.due = data.due.filter(t => !doneToday.has(String(t)));

// ---------- Boxy's calls ----------
// The hourly run happens at :57. It plans a call for :07 when Boxy has a reason, sends a heads-up through Crit Alarm
// (priority 4: one sound, no alarm) and the widget shows him picking up the phone. The run then waits until :07 and runs
// this script again with --phase ring and a fresh Log and Settings: if a reason is still there, he gets a notification
// (priority 4 again, never the priority 5 alarm: he doesn't want the noise). Up to 3 of them, at :07, :09 and :12 (--buzz).
// Any new Log row since the heads-up (a check-in, a cleared inbox) or quiet mode ends them. A deadline alone buzzes once.
// Reasons: a check-in he still wants (10 minutes after its end), an overdue inbox, a deadline tomorrow.
// Never before 09:00 or after 22:30, never during an event or meeting, or a block that takes his full attention or body
// (uses mind or body, or alone), never while Settings quiet_until is ahead, at most once in 50 minutes.
const CALL_FROM = 9 * 60, CALL_TO = 22 * 60 + 30;
const DND = b => b.k === "event" || (b.row && /(^|;)(alone)(;|$)/.test(String(b.row[12] || ""))) || (b.row && /(^|,)(mind|body)(,|$)/.test(rule(b.row, "uses")));
// Once a day: Settings call_hours (default "17", so 17:07; several as "13,17"). Busy then? The first free :07 after it.
const callHours = (setting("call_hours") || "17").split(",").map(Number).filter(h => h >= 0 && h < 24);
const busyAt = m => blocks.some(b => DND(b) && b.s <= m + 2 && m < b.e);
const quietRaw = setting("quiet_until"), qm = /^(\d{4}-\d{2}-\d{2})[ T](\d{1,2}):(\d{2})$/.exec(quietRaw);
const quietUntil = qm ? epoch(qm[1], +qm[2] * 60 + +qm[3]) * 1000 : (Date.parse(quietRaw) || 0);
const isSlot = h => { const from = Math.max(-1, ...callHours.filter(x => x <= h)); if (from < 0) return false; for (let x = from; x < h; x++) if (!busyAt(x * 60 + 7)) return false; return true; };
function reasons(ms) {
  const l = local(ms), m = l.date === today ? l.min : 24 * 60 + l.min, out = [];
  if (m < CALL_FROM || m > CALL_TO || !isSlot(Math.floor(m / 60)) || busyAt(m) || ms < quietUntil) return { why: [], quiet: true };
  const open = asks.filter(a => toMin(a.e) + 10 <= m).length;
  if (open) out.push(open + (open === 1 ? " thing" : " things") + " to tell me about");
  if (boxSt) { const r = BOXY.mood(ms, boxSt, zone); if (r.late && !r.dead) out.push("an overdue inbox"); }
  const due = Array.isArray(data.due) ? data.due.length : 0;
  if (due) out.push(due + (due === 1 ? " deadline" : " deadlines") + " tomorrow");
  return { why: out, quiet: false };
}
// the call time: the next :07 at least 5 minutes away
const nextCall = (ms => { const l = local(ms); let t = epoch(l.date, Math.floor(l.min / 60) * 60 + 7) * 1000; while (t - ms < 5 * 60000) t += 3600000; return t; })(now);
const phase = args.phase === "ring" ? "ring" : "warn";
const lastCall = Date.parse(data.called || "") || 0;
const ringAt = phase === "ring" ? (Date.parse(args["ring-at"] || "") || now) : nextCall;
const buzz = phase === "ring" ? Math.min(3, Math.max(1, +args.buzz || 1)) : 0;
const answered = phase === "ring" && logRows.length > 1 && data.call_log > 0 && logRows.length > data.call_log;
const why = args["no-call"] || answered || (buzz < 2 && ringAt - lastCall < 50 * 60000) ? [] : reasons(phase === "ring" ? Math.max(now, ringAt) : ringAt).why;
data.call = why.length ? { at: iso(ringAt), why: why.slice(0, 3) } : null;
if (phase === "warn") data.call_log = logRows.length;
const waitS = phase === "warn" && why.length ? Math.max(0, Math.min(590, Math.round((args.now ? ringAt - now : ringAt - Date.now()) / 1000))) : 0;
data.upd = new Date(now).toISOString().replace(/\.\d{3}Z$/, "Z");
fs.writeFileSync(args.out || "data.json", JSON.stringify(data));

// ---------- notifications (ntfy) ----------
// Start nudges are set by the nightly run and the planner. Here: follow moves made straight in Google Calendar, cancel
// nudges of things benched or already done, retire the old per-item check-in pings, and one evening round-up at 21:00
// when Boxy still has questions about today (the widget's bubble shows them during the day).
const topic = setting("ntfy_topic");
const jobs = [];
if (topic && /^[\w-]{16,64}$/.test(topic) && !args["no-ntfy"]) {
  const ICON = "https://raw.githubusercontent.com/Edovin/boxy-public/main/img/";
  const post = (id, at, title, body, pic) => jobs.push(["POST", `https://ntfy.sh/${topic}/${id}?` + new URLSearchParams({ at: String(at), title, tags: "package", attach: ICON + pic + ".png", filename: "boxy.png" }), body]);
  const del = id => jobs.push(["DELETE", `https://ntfy.sh/${topic}/${id}`]);
  const nowS = Math.floor(now / 1000);
  for (const r of plan) {
    const ev = String(r[14] || "").trim(), kind = String(r[3] || "").trim().toLowerCase(), date = String(r[0] || "").slice(0, 10);
    if (!ev || !(SYNCED.has(kind) || kind === "bench") || date < today) continue;
    del("c-" + ev);   // the old "How did it go?" pings: the widget's bubble and the round-up do that now
    const title = String(r[4] || "").trim();
    if (kind === "bench" || doneToday.has(title)) del("s-" + ev);
  }
  for (const m of moved) {
    const at = epoch(today, m.s); if (at <= nowS + 30) continue;
    const b = blocks.find(x => x.ev === m.ev), M = b && b.bx ? blocks.filter(x => x.bx === b.bx) : null;
    if (M && M[0] !== b) { del("s-" + m.ev); continue; }
    post("s-" + m.ev, at, `${hm(m.s)} · ${M ? "📦 " + b.b : m.title.slice(0, 50)}`, M ? `${M.length} in one go` : "Your " + hm(m.s) + " task", "watching");
  }
  // what Boxy rearranged this hour
  for (const m of moves) if (m.to === "bench" && m.ev) del("s-" + m.ev);
  if (moves.length) post("m-" + today + "-" + pad(Math.floor(nowMin / 60)), nowS, "Boxy rearranged your day", moves.map(m => m.title.slice(0, 40) + (m.to === "bench" ? " → bench" : " → " + m.s)).join(", "), "calm");
  // the heads-up 10 minutes before Boxy's next call (cleared when he has no reason)
  // the heads-up now comes from Crit Alarm; clear any old ntfy one
  del("w-" + local(ringAt).date + "-" + pad(Math.floor(local(ringAt).min / 60)));
  const roundAt = epoch(today, 21 * 60), open = asks.filter(a => toMin(a.e) + 10 <= 21 * 60).length;
  if (roundAt > nowS + 60) { if (open) post("r-" + today, roundAt, "Boxy has questions", `How did today go? ${open} ${open === 1 ? "thing" : "things"} to tell him about. Open Boxy.`, "calm"); else del("r-" + today); }
  for (const [method, url, body] of jobs) {
    try { execFileSync("curl", ["-s", "-o", "/dev/null", "-w", "%{http_code}", "-X", method, ...(body ? ["--data-binary", body] : []), url], { timeout: 15000 }); } catch (e) {}
  }
}
// ---------- the heads-up and the call itself (Crit Alarm) ----------
const critUrl = setting("crit_url"), critToken = setting("crit_token");
let sent = "";
const crit = (prio, title, body) => {
  if (!/^https:\/\/[\w.-]+\/[\w-]+$/.test(critUrl) || !/^[\w-]{8,200}$/.test(critToken) || args["no-crit"]) return false;
  try { execFileSync("curl", ["-s", "-o", "/dev/null", "-X", "POST", critUrl, "-H", "Authorization: Bearer " + critToken, "-H", "Priority: " + prio, "-H", "Title: " + title, "-H", "Tags: boxy", "--data-binary", body], { timeout: 15000 }); return true; } catch (e) { return false; }
};
const said1 = why.join(", ").replace(/^./, c => c.toUpperCase());
if (why.length && phase === "warn" && ringAt - now > 60000 && crit(4, "Boxy is picking up the phone 📞", `I'll buzz you at ${hm(local(ringAt).min)}. ${said1}. Tell me in Boxy first and I won't.`)) sent = "headsup";
if (why.length && phase === "ring" && crit(4, ["Boxy is calling 📞", "Boxy is still calling 📞", "Boxy hangs up 📞"][buzz - 1], [`${said1}. Open Boxy and tell me.`, `Still here. ${said1}.`, `Fine, I'll try later. ${said1}.`][buzz - 1])) { sent = "buzz" + buzz; if (buzz === 1) data.called = iso(now); }
const more = phase === "ring" && buzz < 3 && why.some(w => !/deadlines? tomorrow$/.test(w));
const next = more ? { buzz: buzz + 1, wait_s: Math.max(0, Math.min(590, Math.round((ringAt + [0, 2, 5][buzz] * 60000 - (args.now ? now : Date.now())) / 1000))) } : null;
if (phase === "ring" && !why.length) data.call = null;
fs.writeFileSync(args.out || "data.json", JSON.stringify(data));
console.log(JSON.stringify({ ok: true, today, mood: logRows.length > 1 ? BOXY.fromLog(logRows.slice(1), now, zone).mood.mood : "?", plan: data.plan.length, asks: data.asks.length, moved: moved.length, ntfy: jobs.length, bytes: fs.statSync(args.out || "data.json").size, phase, call: data.call ? data.call.at : null, sent, wait_s: waitS, next, moves: writes, burned: burnedOut.map(iso), inbox: data.inbox || null }));
