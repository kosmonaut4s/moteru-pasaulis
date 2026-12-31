/* Programėlės diegimas, visas ekranas, atnaujinimai */
let instEv = null;
const isApp = () => ["fullscreen", "standalone", "minimal-ui"].some(m => matchMedia(`(display-mode:${m})`).matches && !document.fullscreenElement) || navigator.standalone === true;
const isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
const canFull = () => !!document.documentElement.requestFullscreen && !window.claude;
addEventListener("beforeinstallprompt", e => { e.preventDefault(); instEv = e; if (S?.onb && !locked && ["pradzia", "nuostatos"].includes(here()) && !/INPUT|TEXTAREA/.test(document.activeElement?.tagName)) rr(); });
addEventListener("appinstalled", () => { instEv = null; S.prefs.inst = true; save(); toast("Programėlė įdiegta. Rasi ją pagrindiniame ekrane."); rr(); });
async function goFull() { if (!canFull() || document.fullscreenElement || isApp()) return; try { await document.documentElement.requestFullscreen({ navigationUI: "hide" }); } catch {} }
let leftFull = false;
document.addEventListener("fullscreenchange", () => { if (!document.fullscreenElement && !matchMedia("(pointer:coarse)").matches) leftFull = true; }); // kompiuteryje Esc gerbiame iki kito atidarymo
document.addEventListener("click", e => { // naršyklė visą ekraną leidžia tik po paspaudimo
  if (!S?.prefs?.full || leftFull) return; const t = e.target, act = t.closest("button,a,label,input,select,textarea,summary");
  if (!act || act.matches('a[href^="#"]') || act.closest(".onb")) { if (!act?.matches("input,select,textarea,label")) goFull(); }
});
async function install() { if (instEv) { const e = instEv; instEv = null; await e.prompt(); return; }
  modal("Įsidiek programėlę", isIOS ? `<ol><li>Atidaryk šį puslapį „Safari“ naršyklėje.</li><li>Paspausk „Bendrinti“ (kvadratas su rodykle aukštyn).</li><li>Pasirink „Pridėti prie pradžios ekrano“.</li><li>Atidaryk „Moterų pasaulį“ iš savo ekrano.</li></ol><p class="note mt">Kai kurie įrašai iš naršyklės į įdiegtą programėlę nepersikelia, todėl geriausia įsidiegti prieš pradedant pildyti.</p>`
  : `<ol><li>Atidaryk naršyklės meniu (trys taškai).</li><li>Pasirink „Įdiegti programėlę“ arba „Pridėti prie pagrindinio ekrano“.</li><li>Atidaryk „Moterų pasaulį“ iš savo ekrano.</li></ol><p class="note mt">Jei atidarei nuorodą „Messenger“, „Instagram“ ar kitoje programėlėje, pirma pasirink „Atidaryti naršyklėje“.</p>`); }
const instCard = () => isApp() || S.prefs.inst || window.claude ? "" : `<section class="s"><div class="card fld inst"><img src="icon-192.png" alt=""><div><h3>Įsidiek į telefoną</h3><p>Atsidarys per visą ekraną, kaip tikra programėlė, ir veiks be interneto.</p><div class="row mt"><button class="btn" data-a="install">Įdiegti</button><button class="btn l" data-a="instno">Ne dabar</button></div></div></div></section>`;
const appSet = () => window.claude ? "" : `<div class="card"><h3>Programėlė</h3><p>${isApp() ? "Įdiegta. Atsidaro per visą ekraną." : "Įdiegta programėlė visada atsidaro per visą ekraną."}</p>${isApp() ? "" : `<button class="btn" data-a="install">Įdiegti</button>`}${canFull() && !isApp() ? `<label class="ck mt"><input type="checkbox" data-c="full" ${S.prefs.full ? "checked" : ""}><span>Ir naršyklėje rodyti per visą ekraną</span></label>` : ""}</div>`;
function startSW() { if (!("serviceWorker" in navigator) || window.claude || !location.protocol.startsWith("http")) return;
  const had = !!navigator.serviceWorker.controller; let done = false;
  navigator.serviceWorker.addEventListener("controllerchange", () => { if (!had || done) return; done = true; const go = () => { if (!document.activeElement?.matches("input,textarea,select") && !dlg.open && !U.g && !U.t && !vault && !pv && !mainKey) location.reload(); }; document.hidden ? go() : setTimeout(go, 600); });
  navigator.serviceWorker.register("sw.js", { updateViaCache: "none" }).then(r => document.addEventListener("visibilitychange", () => document.hidden || r.update().catch(() => {}))).catch(e => console.warn("Veikimas be interneto neįjungtas:", e.message)); }
const keepData = () => navigator.storage?.persist?.().catch(() => {}); // prašome naršyklės neišvalyti įrašų
