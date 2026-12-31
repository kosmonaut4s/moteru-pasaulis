/* Diuka (šuo) ir Ryžė (katė): gyva scena pradžioje ir trumpos reakcijos. Judesiai – iš 3D modelių su griaučiais atvaizduoti kadrai. */
// 3D modelių atvaizduotos juostos: [kadro plotis, aukštis, kadrai, trukmė s, mastelis]
const SP = {"d-eiti": [306, 209, 16, 0.85, 0.4959], "d-begti": [299, 224, 12, 0.55, 0.515], "d-stoveti": [217, 226, 16, 2, 0.4386], "d-sedeti": [182, 257, 16, 2.4, 0.4196], "d-miegoti": [277, 157, 16, 3.2, 0.4577], "d-sokti": [167, 256, 16, 1.25, 0.5722], "d-loti": [202, 233, 16, 1.6, 0.4386], "c-eiti": [306, 176, 16, 0.85, 0.4577], "c-stoveti": [207, 201, 16, 2.8, 0.4005], "c-sedeti": [207, 227, 16, 2.4, 0.3624], "c-miegoti": [203, 122, 16, 3.2, 0.4386], "c-sokti": [165, 246, 16, 1.25, 0.5341], "c-loti": [203, 202, 16, 1.6, 0.4005]};
const PETDO = { sit: ["sedeti", "stoveti"], play: ["sokti", "loti"], rest: ["miegoti"] };
const PN = { d: "Diuka", c: "Ryžė" }, one = a => a[Math.random() * a.length | 0];
let ST = null; // gyva scena; perpiešiant puslapį elementas perkeliamas, todėl judesys nenutrūksta
const night = () => { const h = new Date().getHours(); return h >= 16 && new Date().getMonth() % 11 < 2 || h >= 20 || h < 7; };
function stageHtml() { return `<div id="stage"></div>`; }
function stageNew() {
  const el = document.createElement("div"); el.id = "stage"; el.innerHTML = ["c", "d"].map(k => `<div class="pw" data-p="${k}"><button data-a="petme" data-v="${k}" aria-label="Paglostyti ${k === "d" ? "Diuką" : "Ryžę"}"><i class="sp"></i></button></div>`).join("") + `<p class="bub" role="status"></p>`;
  const P = ["d", "c"].map(id => ({ id, el: $(`[data-p=${id}]`, el), sp: $(`[data-p=${id}] .sp`, el), x: id === "d" ? 56 : 12, until: 0 })), s = { el, P };
  const pose = (p, n, flip = 1, once) => { const k = p.id + "-" + n, [w, h, f, d, m] = SP[k]; p.n = n; p.sp.style.cssText = `width:${w * m}px;height:${h * m}px;background:url(img/3d/${k}.webp) 0 0/${w * m * f}px 100% no-repeat;--e:${-w * m * f}px;transform:scaleX(${flip});animation:spr ${d}s steps(${f}) ${once ? 2 : "infinite"}`; };
  const go = (p, x, run) => { const d = Math.abs(x - p.x); if (d < 4) return rest(p); const t = d / (run ? 30 : p.id === "d" ? 12 : 9); p.el.style.transition = `left ${t}s linear`; void p.el.offsetWidth; p.el.style.left = x + "%"; pose(p, run ? "begti" : "eiti", x > p.x ? 1 : -1); p.x = x; p.until = Date.now() + t * 1000; };
  const rest = p => { const r = Math.random(), k = r < .62 ? "sit" : r < .82 ? "play" : "rest"; pose(p, one(PETDO[k]), Math.random() < .3 ? -1 : 1); p.until = Date.now() + (k === "rest" ? 11000 : k === "play" ? 2700 : 4000 + Math.random() * 4500); p.moving = 0; };
  s.say = (id, t, n) => { const p = P.find(x => x.id === id), b = $(".bub", el), r = el.getBoundingClientRect(), q = p.el.getBoundingClientRect(); if (r.width) p.x = Math.max(0, Math.min(66, (q.left - r.left) / r.width * 100)); p.el.style.transition = "none"; p.el.style.left = p.x + "%"; pose(p, /miega|murkia|guli/.test(n) ? "miegoti" : /sedi|letena|klaus|34|ramus|ziuri/.test(n) ? "sedeti" : /juok|ziov/.test(n) ? "loti" : "sokti"); p.until = Date.now() + 5200; p.moving = 0; b.textContent = t; b.classList.add("on"); clearTimeout(s.bt); s.bt = setTimeout(() => b.classList.remove("on"), 5600); };
  setTimeout(() => Object.keys(SP).forEach(k => new Image().src = `img/3d/${k}.webp`), 1500);
  P.forEach(p => { p.el.style.left = p.x + "%"; pose(p, p.id === "d" ? "stoveti" : "sedeti"); p.until = Date.now() + 3000 + (p.id === "c" ? 2500 : 0); });
  s.t = setInterval(() => { if (!el.isConnected) { clearInterval(s.t); if (ST === s) ST = null; return; } if (document.hidden || calm()) return; for (const p of P) if (Date.now() > p.until) { if (p.moving) rest(p); else { p.moving = 1; const o = P.find(q => q !== p).x; let x, i = 0; do x = 1 + Math.random() * 64; while (Math.abs(x - o) < 28 && ++i < 12); go(p, x, p.id === "d" && Math.random() < .4); } } }, 250);
  return ST = s;
}
function stageMount() { const h = $("#stage"); if (!h) return; if (ST && ST.el !== h) h.replaceWith(ST.el); else if (!ST) h.replaceWith(stageNew().el); }
function petSay(id, n, t) { const r = ST?.el.isConnected && ST.el.getBoundingClientRect(); if (r && r.bottom > 40 && r.top < innerHeight - 90) ST.say(id, t, n); else toast(t, n); }
function petWelcome() { // sugrįžus – trumpas pasisveikinimas, be priekaištų dėl praleistų dienų
  if (!S.onb || locked || here() !== "pradzia") return; const t = today(), l = S.gd.seen; S.gd.seen = t; if (l === t) return; save(); const away = l ? dn(t) - dn(l) : 0;
  setTimeout(() => away > 2 ? petSay("d", "d-dziaug", `Diuka taip laukė! Ir Ryžė laukė, tik neprisipažins.`) : petSay("d", "d-letena", `Diuka sveikinasi. Labas, ${nick("vardas") || "gražuole"}!`), 900); }
