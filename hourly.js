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
if (logRows.length > 1) {
  const rows = logRows.slice(1);
  const { st, burned } = BOXY.fromLog(rows, now, zone);
  const iso = t => (t == null ? "" : new Date(t).toISOString().replace(/\.\d{3}Z$/, "Z"));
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
  blocks.push({ s, e, t: title, n: rule(r, "nick"), k: kind, b: rule(r, "box") ? rule(r, "boxname") || "Box" : "", bx: rule(r, "box"), ev, row: r });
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
// the widget shows the short name ("nick" in Rules) where the nightly run gave one
data.plan = blocks.slice(0, 30).map(b => ({ s: hm(b.s), e: hm(Math.min(b.e, 24 * 60 - 1)), t: (b.n || b.t).slice(0, 60), k: b.k, b: b.b.slice(0, 30) }));
data.plan_date = today;

// ---------- check-ins Boxy still wants (answered ones are "checkin" rows in today's Log) ----------
const said = new Set(logRows.filter(r => String(r[1]) === "checkin" && String(r[0]).slice(0, 10) === today).map(r => String(r[3] || "").replace(/^\w+: /, "")));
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
// focus: drop what he already ticked off today
const doneToday = new Set(logRows.filter(r => String(r[1]) === "checkin" && /^done: /.test(String(r[3] || "")) && String(r[0]).slice(0, 10) === today).map(r => String(r[3]).slice(6)));
if (Array.isArray(data.focus)) data.focus = data.focus.filter(f => !doneToday.has(f.title));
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
  const roundAt = epoch(today, 21 * 60), open = asks.filter(a => toMin(a.e) + 10 <= 21 * 60).length;
  if (roundAt > nowS + 60) { if (open) post("r-" + today, roundAt, "Boxy has questions", `How did today go? ${open} ${open === 1 ? "thing" : "things"} to tell him about. Open Boxy.`, "calm"); else del("r-" + today); }
  for (const [method, url, body] of jobs) {
    try { execFileSync("curl", ["-s", "-o", "/dev/null", "-w", "%{http_code}", "-X", method, ...(body ? ["--data-binary", body] : []), url], { timeout: 15000 }); } catch (e) {}
  }
}
console.log(JSON.stringify({ ok: true, today, mood: logRows.length > 1 ? BOXY.fromLog(logRows.slice(1), now, zone).mood.mood : "?", plan: data.plan.length, asks: data.asks.length, moved: moved.length, ntfy: jobs.length, bytes: fs.statSync(args.out || "data.json").size }));
