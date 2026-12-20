// Boxy's clock: the one rule that the widget, the morning brief and the nightly job all follow.
//
// - Cleared to zero: proud for 20 h, calm for 4 h. After 24 h he is overdue.
// - Overdue time counts only while Edvin is awake (08:00 to 23:00 on his own clock):
//   suspicious, bored after 3 h, annoyed 6, bloodthirsty 8, demonic 10, dead at 12.
// - A cigar (earned now and then from the morning surprises) saves him: when he would die,
//   he lights one, chills, and his 24 h start again from that moment. One cigar each time.
// - Dead: halo on the first day, then begging (the hobo box), then eerie (the ghost), and round again.
// - Pictures: look() dresses the mood up: sleeping at night; while overdue a second picture per stage
//   (watching, letter, calling, buried) that changes from one overdue day to the next; when proud:
//   revived after a death, welcome back after a vacation, New Year and Christmas, 7- and 30-day streaks,
//   an arc (Sherlock, Taco Cat), rain, gym, work hours, and now and then an easter egg.
// - Vacation: from a trip in the calendar. Between its start and end nothing counts;
//   his 24 h start again when it ends.
//
// Command line (the nightly job and inbox chats):
//   node boxy.js log.json [zone] [nowISO]
// log.json is the Log sheet's values (rows of Date, Type, Items, Notes, Time (UTC)).
// It prints the inbox object for the widget's data.json, the cigars burned so far, and "next":
// when Boxy dies next if nothing is cleared (dies), 2 hours before (warn), and whether a cigar saves him.

const BOXY = (() => {
  const H = 3600000, STEP = H / 2, DAY = 24 * H;
  const fmt = new Map();
  const hourIn = (ms, zone) => {
    if (!fmt.has(zone)) fmt.set(zone, new Intl.DateTimeFormat("en-US", { hour: "numeric", hourCycle: "h23", timeZone: zone }));
    return +fmt.get(zone).format(new Date(ms)) % 24;
  };
  const awake = (ms, zone) => { const h = hourIn(ms, zone); return h >= 8 && h < 23; };
  const pfmt = new Map();
  const partsIn = (ms, zone) => {
    if (!pfmt.has(zone)) pfmt.set(zone, new Intl.DateTimeFormat("en-US", { month: "numeric", day: "numeric", weekday: "short", timeZone: zone }));
    const p = {}; for (const { type, value } of pfmt.get(zone).formatToParts(new Date(ms))) p[type] = value;
    return { month: +p.month, day: +p.day, dow: ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"].indexOf(p.weekday) };
  };
  const deathAt = (due, zone) => { let t = due, woke = 0; while (woke < 12 * H) { if (awake(t, zone)) woke += STEP; t += STEP; } return t; };
  const overdue = (due, now, zone) => { let woke = 0; for (let t = due; t < now && woke < 12 * H; t += STEP) if (awake(t, zone)) woke += Math.min(STEP, now - t); return woke / H; };
  const LADDER = [[3, "suspicious"], [6, "bored"], [8, "annoyed"], [10, "bloodthirsty"], [12, "demonic"]];
  const DEAD = ["dead", "begging", "eerie"];

  // st: { at: ms of the last clear or null, lit: ms of the last cigar or null, cigars: count left, away: [start, end] or null }
  function mood(now, st, zone) {
    const away = st.away, burns = [];
    let n = st.cigars || 0, c = st.at == null ? null : st.at, chill = false;
    if (away && now >= away[0] && now < away[1]) return { mood: "vacation", n, burns, c };
    if (st.lit != null && (c == null || st.lit > c)) { c = st.lit; chill = true; }
    if (away && now >= away[1] && (c == null || away[1] > c)) { c = away[1]; chill = false; }
    if (c == null) return { mood: "calm", n, burns, c };
    for (let k = 0; k < 400; k++) {
      const due = c + DAY;
      if (now < due) return { mood: chill ? "chillin" : now < due - 4 * H ? "proud" : "calm", n, burns, c, chill };
      const d = deathAt(due, zone);
      if (now < d) { const x = overdue(due, now, zone); return { mood: LADDER.find(([h]) => x < h)[1], n, burns, c, late: true, d, saves: n > 0 }; }
      if (n > 0) { n--; burns.push(d); c = d; chill = true; continue; }
      return { mood: DEAD[Math.floor((now - d) / DAY) % DEAD.length], n, burns, c, late: true, dead: true };
    }
    return { mood: "dead", n, burns, c, late: true, dead: true };
  }

  // which picture of Boxy to show: the mood, dressed up for the moment.
  // x: { streak, weather ("rain", ...), arc ("sherlock", "tacocat" or ""), gym (true on a gym day), work: { days: [1,2,4], start: 9, end: 18 } }
  const VARIANTS = { suspicious: ["suspicious", "watching"], bored: ["bored", "letter"], annoyed: ["annoyed", "calling"], bloodthirsty: ["bloodthirsty", "buried"], demonic: ["demonic"] };
  const ARCS = { sherlock: "sherlock", mystery: "sherlock", tacocat: "tacocat" };
  function look(now, st, zone, x = {}) {
    const r = mood(now, st, zone), m = r.mood, h = hourIn(now, zone), d = partsIn(now, zone);
    const out = pic => ({ ...r, pic });
    if (m === "vacation" || r.dead || m === "chillin") return out(m);
    if (h >= 23 || h < 7) return out("sleeping");                      // he sleeps at night, whatever his mood
    if (r.late) { const v = VARIANTS[m] || [m]; return out(v[Math.floor((r.c + DAY) / DAY) % v.length]); }
    if (m !== "proud") return out(m);
    const since = now - r.c, md = d.month * 100 + d.day, w = x.work || { days: [1, 2, 4], start: 9, end: 18 };
    if (st.revived && since < 6 * H) return out("revived");             // the first hours after a death
    if (st.away && r.c === st.away[1] && since < 8 * H) return out("returning");
    if (md === 1231 || md === 101) return out("newyear");
    if (md >= 1220 && md <= 1226) return out("christmas");
    const n = x.streak || 0;
    if (n >= 30 && n % 30 === 0) return out("legend");
    if (n >= 7 && n % 7 === 0) return out("streak");
    if (x.arc && ARCS[x.arc]) return out(ARCS[x.arc]);
    if (x.weather === "rain" && h < 11) return out("rain");
    if (x.gym && h >= 17) return out("gym");
    if (w.days.includes(d.dow) && h >= w.start && h < w.end) return out("office");
    // an easter egg about 1 day in 6, a different one by season
    const dayN = Math.floor((now + 3600000) / DAY);
    if ((dayN * 7919) % 6 === 0) {
      const eggs = ["cevapi", "coffee", "basketball"].concat(d.month <= 2 || d.month === 12 ? ["fondue"] : [], d.month >= 6 && d.month <= 8 ? ["lake"] : []);
      return out(eggs[(dayN * 31) % eggs.length]);
    }
    return out("proud");
  }

  // the whole Log, replayed in order, so cigars are spent exactly when he would have died
  function fromLog(rows, now, zone) {
    const type = r => String(r[1] || "").trim().toLowerCase();
    const when = r => { const t = Date.parse(String(r[4] || "")); return isNaN(t) ? Date.parse(String(r[0] || "").slice(0, 10) + "T21:00:00Z") : t; };
    const ev = [];
    let away = null;
    for (const r of rows || []) {
      const k = type(r);
      if (k === "process") ev.push([when(r), "clear"]);
      else if (k === "cigar") ev.push([when(r), "cigar"]);
      else if (k === "away") {
        const p = String(r[4] || "").split("/").map(Date.parse);
        if (p.length === 2 && !isNaN(p[0]) && !isNaN(p[1]) && p[1] > p[0]) away = p;
      }
    }
    ev.sort((a, b) => a[0] - b[0]);
    const st = { at: null, lit: null, cigars: 0, away: null, revived: false };
    const burned = [];
    for (const [t, k] of ev) {
      if (t > now) break;
      const r = mood(t, st, zone);
      st.cigars = r.n; if (r.burns.length) { st.lit = r.burns[r.burns.length - 1]; burned.push(...r.burns); }
      if (k === "clear") { st.revived = !!r.dead; st.at = t; st.lit = null; }
      else st.cigars++;
    }
    st.away = away;
    const r = mood(now, st, zone);
    st.cigars = r.n; if (r.burns.length) { st.lit = r.burns[r.burns.length - 1]; burned.push(...r.burns); }
    return { st, mood: r, burned };
  }

  // when he dies next (or lights a cigar), if nothing is cleared before: d, and saves = a cigar will save him
  function next(now, st, zone) {
    const r = mood(now, st, zone);
    if (r.dead || r.mood === "vacation" || r.c == null) return null;
    return { d: r.late ? r.d : deathAt(r.c + DAY, zone), saves: r.n > 0 };
  }

  return { mood, fromLog, next, look };
})();

if (typeof module !== "undefined" && require.main === module) {
  const fs = require("fs");
  const [file, zone = "Europe/Zurich", nowArg] = process.argv.slice(2);
  const raw = JSON.parse(fs.readFileSync(file, "utf8"));
  const rows = (Array.isArray(raw) ? raw : raw.values || []).slice(1);
  const now = nowArg ? Date.parse(nowArg) : Date.now();
  const { st, mood, burned } = BOXY.fromLog(rows, now, zone);
  const iso = t => (t == null ? "" : new Date(t).toISOString().replace(/\.\d{3}Z$/, "Z"));
  const days = [...new Set(rows.filter(r => String(r[1] || "").trim().toLowerCase() === "process").map(r => String(r[0]).slice(0, 10)))].sort();
  const done = days[days.length - 1] || "2000-01-01";
  console.log(JSON.stringify({
    inbox: { done, at: iso(st.at) || "2000-01-01T00:00:00Z", away: st.away && st.away[1] > now ? iso(st.away[0]) + "/" + iso(st.away[1]) : "", lit: iso(st.lit), cigars: st.cigars, revived: !!st.revived },
    mood: mood.mood, burned: burned.map(iso),
    // for the phone reminder: when Boxy dies next if nothing is cleared, 2 hours before that, and whether a cigar saves him
    next: (n => n ? { dies: iso(n.d), warn: iso(n.d - 2 * 3600000), cigar: n.saves } : null)(BOXY.next(now, st, zone)),
  }, null, 1));
} else if (typeof module !== "undefined") module.exports = BOXY;
