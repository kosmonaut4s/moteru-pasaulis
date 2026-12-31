/* Programėlės diegimas, visas ekranas, atnaujinimai */
let instEv = null;
const isApp = () => ["fullscreen", "standalone", "minimal-ui"].some(m => matchMedia(`(display-mode:${m})`).matches && !document.fullscreenElement) || navigator.standalone === true;
const isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
const canFull = () => !!document.documentElement.requestFullscreen && !window.claude;
addEventListener("beforeinstallprompt", e => { e.preventDefault(); instEv = e; instWait?.(); offer(); if (S?.onb && !locked && ["pradzia", "nuostatos"].includes(here()) && !/INPUT|TEXTAREA/.test(document.activeElement?.tagName)) rr(); });
addEventListener("appinstalled", () => { instEv = null; ls.set("mp.inst", "1"); if ($("#ins").open) offerView("done"); else toast("Programėlė įrašyta. Rasi ją pagrindiniame ekrane."); if (!locked) rr(); });
/* pasiūlymas įsirašyti iškart atidarius nuorodą */
let instWait = null, offered = false;
const UA = navigator.userAgent, inApp = /FBAN|FBAV|FB_IAB|Instagram|Messenger|Line\/|TikTok|musical_ly|Snapchat|; wv\)/i.test(UA), isAndroid = /Android/i.test(UA);
const SHARE = `<svg class="ic" viewBox="0 0 24 24" aria-label="Bendrinimo ženklas"><path d="M12 15V3M8 7l4-4 4 4M7 11H5v10h14V11h-2"/></svg>`;
function offerView(k) { const pg = location.origin + location.pathname, H = (t, p) => `<img class="insi" src="icon-192.png" alt=""><h2 id="insT">${t}</h2><p>${p}</p>`, no = `<button class="btn l" data-a="insno">Tęsti naršyklėje</button>`;
  $("#ins").innerHTML = `<div class="insb">${({
    ask: () => H("Įsirašyk į telefoną", "„Moterų pasaulis“ atsidarys per visą ekraną, kaip tikra programėlė, ir veiks be interneto. Nereikia nei parduotuvės, nei registracijos.") + `<button class="btn big2" data-a="insgo">Įrašyti į telefoną</button>${no}`,
    wait: () => H("Ruošiu…", "Dar sekundėlę.") ,
    ios: () => H("Liko du paspaudimai", "„iPhone“ neleidžia puslapiui įsirašyti pačiam, todėl padėk jam truputį:") + `<ol class="insl"><li>Paspausk ${SHARE} <b>Bendrinti</b> naršyklės juostoje. Jei jo nematai, pirma atidaryk meniu „•••“.</li><li>Pasirink <b>Pridėti prie pradžios ekrano</b> ir patvirtink <b>Pridėti</b>.</li></ol><p class="sm">Tada atidaryk „Moterų pasaulį“ iš savo ekrano ir pradėk pildyti ten.</p>${no}`,
    menu: () => H("Liko du paspaudimai", "Tavo naršyklė prašo tai padaryti per meniu:") + `<ol class="insl"><li>Atidaryk naršyklės meniu <b>⋮</b>.</li><li>Pasirink <b>Įdiegti programėlę</b> arba <b>Pridėti prie pagrindinio ekrano</b>.</li></ol><p class="sm">Jei tokio punkto nėra, programėlė gali būti jau įrašyta. Patikrink savo ekraną.</p>${no}`,
    inapp: () => H("Atidaryk naršyklėje", `Dabar esi kitos programėlės lange, o iš čia įsirašyti negalima. ${isIOS ? "Atidaryk nuorodą „Safari“ naršyklėje." : "Atidaryk nuorodą „Chrome“ naršyklėje."}`) + (isAndroid ? `<a class="btn big2" href="intent://${pg.replace(/^https?:\/\//, "")}#Intent;scheme=https;package=com.android.chrome;S.browser_fallback_url=${encodeURIComponent(pg)};end">Atidaryti „Chrome“</a>` : `<p class="sm">Dažniausiai tai yra meniu „•••“ ir „Atidaryti naršyklėje“. Arba nukopijuok nuorodą ir įklijuok ją „Safari“.</p>`) + `<button class="btn l" data-a="inscopy">Kopijuoti nuorodą</button><button class="btn l" data-a="insno">Tik pasižiūrėti čia</button>`,
    done: () => H("Įrašyta!", "Rask „Moterų pasaulį“ savo ekrane ir atidaryk jį iš ten.") + `<button class="btn big2" data-a="insno">Gerai</button>`
  })[k]()}</div>`; const d = $("#ins"); if (!d.open) d.showModal(); d.scrollTop = 0; }
function offer() { let s = null; try { s = sessionStorage.getItem("mp.ins"); } catch {}
  if (offered || s || window.claude || isApp() || ls.get("mp.inst") || !(instEv || matchMedia("(pointer:coarse)").matches)) return; offered = true; offerView(inApp ? "inapp" : "ask"); }
async function offerGo() { if (isIOS) return offerView("ios"); if (inApp) return offerView("inapp");
  if (!instEv) { offerView("wait"); await new Promise(ok => { instWait = ok; setTimeout(ok, 3500); }); instWait = null; }
  if (!instEv) return offerView("menu"); const e = instEv; try { await e.prompt(); const c = await e.userChoice; instEv = null; if (c?.outcome === "accepted") offerView("done"); else offerView("ask"); } catch { offerView("menu"); } }
const insInit = () => $("#ins").addEventListener("close", () => { try { sessionStorage.setItem("mp.ins", "1"); } catch {} });
async function goFull() { if (!canFull() || document.fullscreenElement || isApp()) return; try { await document.documentElement.requestFullscreen({ navigationUI: "hide" }); } catch {} }
let leftFull = false;
document.addEventListener("fullscreenchange", () => { if (!document.fullscreenElement && !matchMedia("(pointer:coarse)").matches) leftFull = true; }); // kompiuteryje Esc gerbiame iki kito atidarymo
document.addEventListener("click", e => { // naršyklė visą ekraną leidžia tik po paspaudimo
  if (!S?.prefs?.full || leftFull) return; const t = e.target, act = t.closest("button,a,label,input,select,textarea,summary");
  if (!act || act.matches('a[href^="#"]') || act.closest(".onb")) { if (!act?.matches("input,select,textarea,label")) goFull(); }
});
const install = () => { offered = true; offerView(inApp ? "inapp" : "ask"); offerGo(); };
const instCard = () => isApp() || S.prefs.inst || ls.get("mp.inst") || window.claude ? "" : `<section class="s"><div class="card fld inst"><img src="icon-192.png" alt=""><div><h3>Įsirašyk į telefoną</h3><p>Atsidarys per visą ekraną, kaip tikra programėlė, ir veiks be interneto.</p><div class="row mt"><button class="btn" data-a="install">Įrašyti į telefoną</button><button class="btn l" data-a="instno">Ne dabar</button></div></div></div></section>`;
const appSet = () => window.claude ? "" : `<div class="card"><h3>Programėlė</h3><p>${isApp() ? "Įdiegta. Atsidaro per visą ekraną." : "Įdiegta programėlė visada atsidaro per visą ekraną."}</p>${isApp() ? "" : `<button class="btn" data-a="install">Įrašyti į telefoną</button>`}${canFull() && !isApp() ? `<label class="ck mt"><input type="checkbox" data-c="full" ${S.prefs.full ? "checked" : ""}><span>Ir naršyklėje rodyti per visą ekraną</span></label>` : ""}</div>`;
function startSW() { if (!("serviceWorker" in navigator) || window.claude || !location.protocol.startsWith("http")) return;
  const had = !!navigator.serviceWorker.controller; let done = false;
  navigator.serviceWorker.addEventListener("controllerchange", () => { if (!had || done) return; done = true; const go = () => { if (!document.activeElement?.matches("input,textarea,select") && !dlg.open && !U.g && !U.t && !vault && !pv && !mainKey) location.reload(); }; document.hidden ? go() : setTimeout(go, 600); });
  navigator.serviceWorker.register("sw.js", { updateViaCache: "none" }).then(r => document.addEventListener("visibilitychange", () => document.hidden || r.update().catch(() => {}))).catch(e => console.warn("Veikimas be interneto neįjungtas:", e.message)); }
const keepData = () => navigator.storage?.persist?.().catch(() => {}); // prašome naršyklės neišvalyti įrašų
