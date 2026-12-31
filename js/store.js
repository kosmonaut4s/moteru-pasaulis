/* Saugykla: duomenys lieka šiame įrenginyje. Su PIN jie šifruojami (PBKDF2 + AES-GCM). */
const DB_KEY = "mp.data", DU_KEY = "mp.du";
const fresh = () => { const f = { v: 1, onb: false,
  prof: { name: "Viktorija", nick: "Vika, Viktoriuk", age: "", int: [], goals: [], humor: [] },
  cyc: { mode: "cikl", len: 28, dur: 5 }, per: [], logs: {},
  prefs: { look: "auto", tone: "ros", calm: false, anim: 0, detail: false, full: true, inst: false, v2: true, v3: true, v4: true },
  rem: [], fired: {}, done: {}, read: [], fav: [], pts: {}, chal: {}, rut: [], rdone: {}, plan: [], docq: [], docown: [], ach: [], m: mfresh() }; f.gd = gdStart(f); return f; };
let S, mainKey = null, memOnly = false;
const ls = { get(k) { try { return localStorage.getItem(k); } catch { memOnly = true; return null; } },
  set(k, v) { try { localStorage.setItem(k, v); return true; } catch { memOnly = true; return false; } },
  del(k) { try { localStorage.removeItem(k); } catch {} } };
const b64 = b => { let s = ""; new Uint8Array(b).forEach(x => s += String.fromCharCode(x)); return btoa(s); };
const u8 = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
const canCrypt = () => !!(self.crypto && crypto.subtle);
async function mkKey(pin, salt) {
  const k = await crypto.subtle.importKey("raw", new TextEncoder().encode(pin), "PBKDF2", false, ["deriveKey"]);
  return { salt, key: await crypto.subtle.deriveKey({ name: "PBKDF2", hash: "SHA-256", salt: u8(salt), iterations: 310000 }, k, { name: "AES-GCM", length: 256 }, false, ["encrypt", "decrypt"]) };
}
const newSalt = () => b64(crypto.getRandomValues(new Uint8Array(16)));
async function seal(k, obj) {
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const ct = await crypto.subtle.encrypt({ name: "AES-GCM", iv }, k.key, new TextEncoder().encode(JSON.stringify(obj)));
  return JSON.stringify({ enc: 1, salt: k.salt, iv: b64(iv), ct: b64(ct) });
}
async function unseal(pin, raw) { // grąžina [key, obj]; klaida – neteisingas PIN
  const o = JSON.parse(raw), k = await mkKey(pin, o.salt);
  const d = await crypto.subtle.decrypt({ name: "AES-GCM", iv: u8(o.iv) }, k.key, u8(o.ct));
  return [k, JSON.parse(new TextDecoder().decode(d))];
}
let chain = Promise.resolve();
function save() { // eilė, kad vėlesnis įrašas nebūtų perrašytas ankstesnio
  const snap = JSON.stringify(S), k = mainKey;
  if (!k) { chain = chain.then(() => ls.set(DB_KEY, snap)); return chain; }
  chain = chain.then(async () => ls.set(DB_KEY, await seal(k, JSON.parse(snap)))).catch(() => { memOnly = true; });
  return chain;
}
const ISO = /^\d{4}-\d\d-\d\d$/;
function clean(o) { // importuoti ar seni duomenys: tik žinomi laukai ir tinkami tipai
  const f = fresh(), arr = x => Array.isArray(x) ? x : [], obj = x => x && typeof x === "object" && !Array.isArray(x) ? x : {}, str = (x, n = 4000) => String(x ?? "").slice(0, n), num = (x, a, b, d) => x == null || x === "" || !Number.isFinite(+x) ? d : Math.min(b, Math.max(a, +x));
  const byDay = (x, fn) => Object.fromEntries(Object.entries(obj(x)).filter(([k]) => ISO.test(k)).map(([k, v]) => [k, fn(v)]));
  if (!o || typeof o !== "object") return f;
  const p = obj(o.prof), c = obj(o.cyc), r = obj(o.prefs), strs = x => arr(x).map(y => str(y, 300));
  f.onb = !!o.onb; f.prof = { name: str(p.name, 40), nick: str(p.nick, 80), age: str(p.age, 20), int: strs(p.int), goals: strs(p.goals), humor: strs(p.humor).filter(x => JCATS[x]) };
  f.cyc = { mode: ["cikl", "horm", "off"].includes(c.mode) ? c.mode : "cikl", len: Math.round(num(c.len, 15, 60, 28)), dur: Math.round(num(c.dur, 1, 12, 5)) };
  f.per = arr(o.per).filter(x => x && ISO.test(x.s)).map(x => ({ s: x.s, e: ISO.test(x.e) && x.e >= x.s ? x.e : null })).sort((a, b) => a.s < b.s ? -1 : 1);
  f.logs = byDay(o.logs, v => { v = obj(v); const q = {}; if (MOODS[v.mood]) q.mood = v.mood;
    for (const [k, a, b] of [["energy", 1, 5], ["sleep", 1, 5], ["stress", 1, 5], ["pain", 0, 10], ["head", 0, 3], ["skin", 0, 3], ["app", 0, 2], ["flow", 0, 4], ["water", 0, 30], ["ex", 0, 600]]) { const n = num(v[k], a, b, null); if (n != null) q[k] = n; }
    q.sy = arr(v.sy).filter(x => SYMPT.includes(x)); if (v.note) q.note = str(v.note); return q; });
  f.prefs = { v2: true, v3: true, v4: true, look: r.v4 && ["auto", "light", "dark"].includes(r.look) ? r.look : "auto", tone: ["ros", "lav", "but"].includes(r.tone) ? r.tone : "ros", calm: !!r.calm, anim: [0, 1, 2].includes(r.anim) ? r.anim : 0, detail: !!r.detail, full: r.full !== false, inst: !!r.inst };
  f.rem = arr(o.rem).map((x, i) => ({ id: "r" + i + Math.random().toString(36).slice(2, 7), old: str(obj(x).id, 30), type: str(obj(x).type, 12), title: str(obj(x).title, 120), time: /^\d\d:\d\d$/.test(obj(x).time) ? x.time : "09:00", rep: ["kasdien", "savaite", "karta"].includes(obj(x).rep) ? x.rep : "kasdien", date: ISO.test(obj(x).date) ? x.date : null, before: Math.round(num(obj(x).before, 0, 7, 2)), on: obj(x).on !== false })).filter(x => RTYPE[x.type]);
  const idm = Object.fromEntries(f.rem.map(x => [x.old, x.id])); f.rem.forEach(x => delete x.old);
  for (const [k, v] of Object.entries(obj(o.fired))) if (idm[k] && ISO.test(v)) f.fired[idm[k]] = v;
  f.done = byDay(o.done, v => arr(v).map(x => idm[x]).filter(Boolean)); f.read = arr(o.read).filter(x => ARTICLES.some(a => a.id === x)); f.fav = arr(o.fav).filter(x => JOKES.some(j => j.id === x));
  f.pts = byDay(o.pts, v => Object.fromEntries(["c", "h", "r", "w", "u"].filter(k => obj(v)[k]).map(k => [k, 1]))); f.chal = byDay(o.chal, v => +!!v);
  f.rut = arr(o.rut).map((x, i) => ({ id: "u" + i, t: str(obj(x).t, 80), st: strs(obj(x).st).slice(0, 20) })).filter(x => x.t); const um = Object.fromEntries(arr(o.rut).map((x, i) => [obj(x).id, "u" + i]));
  f.rdone = byDay(o.rdone, v => arr(v).map(x => { const [a, b] = str(x, 20).split(":"); return um[a] ? um[a] + ":" + (+b || 0) : ""; }).filter(Boolean));
  f.plan = arr(o.plan).map(x => ({ d: ISO.test(obj(x).d) ? x.d : today(), k: str(obj(x).k, 40), t: str(obj(x).t, 1000) })); f.docq = strs(o.docq); f.docown = strs(o.docown); f.ach = arr(o.ach).filter(x => ACH.some(a => a[0] === x));
  f.m = mclean(o.m); f.gd = gdClean(o.gd, f); return f;
}
