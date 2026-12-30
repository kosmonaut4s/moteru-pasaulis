/* Datos ir ciklo skaičiavimai. Visos prognozės – tik apytikslės. */
const p2 = n => String(n).padStart(2, "0");
const iso = d => d.getFullYear() + "-" + p2(d.getMonth() + 1) + "-" + p2(d.getDate());
const today = () => iso(new Date());
const dn = s => { const [y, m, d] = s.split("-").map(Number); return Math.round(Date.UTC(y, m - 1, d) / 864e5); };
const nd = n => new Date(n * 864e5).toISOString().slice(0, 10);
const add = (s, k) => nd(dn(s) + k);
const loc = s => { const [y, m, d] = s.split("-").map(Number); return new Date(y, m - 1, d); };
const MGEN = ["sausio", "vasario", "kovo", "balandžio", "gegužės", "birželio", "liepos", "rugpjūčio", "rugsėjo", "spalio", "lapkričio", "gruodžio"];
const MNOM = ["Sausis", "Vasaris", "Kovas", "Balandis", "Gegužė", "Birželis", "Liepa", "Rugpjūtis", "Rugsėjis", "Spalis", "Lapkritis", "Gruodis"];
const WD = ["sekmadienis", "pirmadienis", "antradienis", "trečiadienis", "ketvirtadienis", "penktadienis", "šeštadienis"];
const fd = s => { const d = loc(s); return MGEN[d.getMonth()] + "\u00a0" + d.getDate() + "\u00a0d."; };
const fr = (a, b) => { if (a === b) return fd(a); const x = loc(a), y = loc(b); return x.getMonth() === y.getMonth() ? `${MGEN[x.getMonth()]}\u00a0${x.getDate()}–${y.getDate()}\u00a0d.` : `${MGEN[x.getMonth()]}\u00a0${x.getDate()} – ${MGEN[y.getMonth()]}\u00a0${y.getDate()}\u00a0d.`; };
const pl = (n, a, b, c) => n % 10 === 1 && n % 100 !== 11 ? a : n % 10 === 0 || (n % 100 > 10 && n % 100 < 20) ? c : b;
const dien = n => n + " " + pl(n, "diena", "dienos", "dienų");
const mean = a => a.reduce((x, y) => x + y, 0) / a.length;

function cyc(st = S, now = today()) {
  const per = st.per.filter(p => p.s <= now), T = dn(now);
  const lens = per.slice(1).map((p, i) => ({ s: per[i].s, n: dn(p.s) - dn(per[i].s) }));
  const ok = lens.filter(x => x.n >= 15 && x.n <= 60).slice(-6).map(x => x.n);
  const len = ok.length ? Math.round(mean(ok)) : st.cyc.len;
  const durs = per.filter(p => p.e).slice(-6).map(p => dn(p.e) - dn(p.s) + 1);
  const dur = durs.length ? Math.max(1, Math.round(mean(durs))) : st.cyc.dur;
  const sd = ok.length > 1 ? Math.sqrt(mean(ok.map(x => (x - mean(ok)) ** 2))) : 0;
  const sp = Math.min(5, Math.max(ok.length > 1 ? 1 : 2, Math.ceil(sd)));
  const r = { per, lens, ok, len, dur, sp, mode: st.cyc.mode, has: false, phase: "n" };
  if (st.cyc.mode === "off" || !per.length) return r;
  const last = per[per.length - 1]; r.last = last; r.has = true;
  r.day = T - dn(last.s) + 1; r.next = add(last.s, len); r.late = Math.max(0, T - dn(r.next));
  r.stale = r.late > 30; // per seni duomenys prognozei
  if (r.stale) { r.has = false; return r; }
  r.nextFrom = add(r.next, -sp); r.nextTo = add(r.next, sp);
  if (st.cyc.mode === "cikl") { const o = r.late ? add(r.next, len - 14) : add(r.next, -14); r.ov = o; r.ovA = add(o, -sp); r.ovB = add(o, sp); r.feA = add(o, -5 - sp); r.feB = add(o, sp); }
  r.phase = phaseOn(now, r).ph; r.bleed = bleedOn(now, r);
  return r;
}
const bleedOn = (d, r) => r.per.some(p => p.s <= d && d <= (p.e || nd(Math.min(dn(today()), dn(p.s) + r.dur - 1))));
const phaseDay = (d, len, dur) => d <= dur ? "m" : Math.abs(d - (len - 13)) <= 1 ? "o" : d < len - 13 ? "f" : "l";
function phaseOn(d, r) { // d – data; tinka praeičiai ir prognozei
  if (r.mode === "off" || !r.per.length || d < r.per[0].s) return { ph: "n" };
  let i = r.per.length - 1; while (r.per[i].s > d) i--;
  let s = dn(r.per[i].s), D = dn(d), len = r.per[i + 1] ? dn(r.per[i + 1].s) - s : r.len, pred = false;
  const T = dn(today());
  if (!r.per[i + 1] && D > T && D - s >= len) { s += Math.floor((D - s) / len) * len; pred = true; }
  const day = D - s + 1, p = r.per[i], dur = pred ? r.dur : p.e ? dn(p.e) - dn(p.s) + 1 : r.dur;
  if (r.mode === "horm") return { ph: day <= dur ? "m" : "n", day, pred };
  return { ph: phaseDay(day, len, dur), day, pred: pred || D > T };
}
function marks(d, r) { // kalendoriaus žymos
  const m = {}; if (r.per.length && bleedOn(d, r)) m.bl = 1;
  if (r.has && r.mode !== "off") { const D = dn(d), n = dn(r.next), T = dn(today());
    for (let k = 0; k < 3; k++) { const a = n + k * r.len; if (r.late && k === 0) continue;
      if (D > T && D >= a && D < a + r.dur) m.pr = 1;
      if (r.mode === "cikl") { const o = a - 14; if (Math.abs(D - o) <= 1) m.ov = 1; else if (D >= o - 5 - r.sp && D <= o + r.sp) m.fe = 1; } } }
  if (m.bl || m.pr) { delete m.fe; delete m.ov; } return m;
}
function setStart(d) {
  if (d > today()) return "Ateities pažymėti negalima. Net mes to nemokame.";
  const same = S.per.find(p => p.s <= d && p.e && d <= p.e); if (same) { same.s = d; return ""; }
  if (S.per.some(p => p.s === d)) return "Ši pradžia jau pažymėta.";
  const nx = S.per.find(p => p.s > d && dn(p.s) - dn(d) < 10); if (nx) { nx.s = d; return ""; }
  if (S.per.some(p => p.s < d && dn(d) - dn(p.s) < 10)) return "Prieš mažiau nei 10 dienų jau pažymėta pradžia. Jei suklydai, pirma ištrink ankstesnę. Jei tai tepliojimas, pažymėk jį dienoraštyje.";
  S.per.push({ s: d, e: null }); S.per.sort((a, b) => a.s < b.s ? -1 : 1); return "";
}
function setEnd(d) {
  if (d > today()) return "Pabaigos ateityje pažymėti negalima.";
  const p = [...S.per].reverse().find(p => p.s <= d); if (!p) return "Pirma pažymėk pradžią.";
  if (dn(d) - dn(p.s) > 20) return "Nuo pradžios praėjo daugiau nei 20 dienų. Patikrink datas. Jei tikrai kraujuoji taip ilgai, kreipkis į gydytoją.";
  p.e = d; return "";
}
function insights(r) { // tik iš tikrų įrašų, be priežastinių išvadų
  const o = [], L = S.logs, ks = Object.keys(L).sort();
  if (r.ok.length >= 3) { const mn = Math.min(...r.ok), mx = Math.max(...r.ok);
    o.push(mx - mn <= 7 ? `Paskutiniai tavo ciklai truko ${mn}–${mx} d. Svyravimas nedidelis.` : `Ciklo ilgis svyravo nuo ${mn} iki ${mx} d. Jei tai tau naujas dalykas arba kartojasi, verta aptarti su gydytoju.`); }
  if (r.ok.length >= 2 && (r.len < 21 || r.len > 35)) o.push(`Vidutinis ciklas – ${r.len} d. Įprastos ribos yra 21–35 d., todėl pasitark su gydytoju.`);
  const lg = r.per.filter(p => p.e && dn(p.e) - dn(p.s) + 1 > 7).length; if (lg) o.push(`Mėnesinės ilgiau nei 7 dienas: ${lg} ${pl(lg, "kartą", "kartus", "kartų")}. Apie tai verta pasakyti gydytojui.`);
  if (r.late > 7 && r.has) o.push(`Pagal skaičiavimą mėnesinės vėluoja ${dien(r.late)}. Jei nėštumas įmanomas, pasidaryk testą.`);
  const starts = r.per.slice(1).slice(-3), near = d => starts.some(p => d < p.s && dn(p.s) - dn(d) <= 5);
  const from = r.per.length ? r.per[Math.max(0, r.per.length - 1 - starts.length)].s : "", in_ = ks.filter(d => d >= from && near(d)), out = ks.filter(d => d >= from && !near(d));
  if (starts.length >= 2 && in_.length >= 4 && out.length >= 6) {
    const cn = (a, f) => a.filter(d => f(L[d])).length / a.length;
    const test = [["jautiesi pavargusi", x => x.mood === "pavargusi" || (x.energy && x.energy <= 2)], ["pasižymi dirglumą ar pyktį", x => x.mood === "pikta" || x.sy?.includes("Dirglumas")], ["skauda galvą", x => x.head > 0 || x.sy?.includes("Galvos skausmas")], ["miegi prasčiau", x => x.sleep && x.sleep <= 2], ["tave vargina pilvo pūtimas", x => x.sy?.includes("Pilvo pūtimas")], ["pasižymi spuogelius", x => x.sy?.includes("Spuogeliai") || x.skin === 3]];
    for (const [t, f] of test) { const cyclesHit = starts.filter(p => in_.some(d => d < p.s && dn(p.s) - dn(d) <= 5 && f(L[d]))).length; if (cyclesHit >= 2 && cn(in_, f) >= .4 && cn(in_, f) > cn(out, f) * 1.6) o.push(`Per paskutinius ${starts.length} ciklus prieš mėnesines dažniau ${t}. Tai tik tavo įrašų tendencija, ne diagnozė.`); }
  }
  const sl = ks.slice(-60).map(d => L[d]).filter(x => x.sleep && x.energy), g = sl.filter(x => x.sleep >= 4), b = sl.filter(x => x.sleep <= 2);
  if (g.length >= 3 && b.length >= 3 && mean(g.map(x => x.energy)) - mean(b.map(x => x.energy)) >= .8) o.push(`Po geros nakties energijos vidurkis ${mean(g.map(x => x.energy)).toFixed(1).replace(".", ",")}, po prastos ${mean(b.map(x => x.energy)).toFixed(1).replace(".", ",")} iš 5.`);
  if (ks.slice(-60).filter(d => L[d].pain >= 8).length >= 2) o.push("Kelis kartus pažymėjai labai stiprų skausmą. Tokio skausmo nereikia kęsti: pasikalbėk su gydytoju.");
  return o;
}
