# Moterų pasaulis

Statische Web-App (HTML/CSS/JS, kein Build nötig; einziges Fremdpaket ist three.js, fertig gebündelt in `js/sodas3d.js`).

- **Hosten:** Ordnerinhalt auf einen beliebigen HTTPS-Webspace legen (z. B. GitHub Pages, Netlify Drop). Danach ist sie als App installierbar und läuft offline. PIN und Benachrichtigungen brauchen HTTPS.
- **Lokal testen:** `python3 -m http.server` im Ordner, dann `http://localhost:8000`.
- **Update:** nach Änderungen in `sw.js` die Version (`mp-10` usw.) erhöhen, sonst zeigt der Cache die alte Fassung. Schlüssel `mp.data` und `mp.du` nicht umbenennen, dort liegen die Einträge.
- **Dateien:** `js/data-*.js` Texte, `js/store.js` Speicher und Verschlüsselung, `js/cycle.js` Zyklusrechnung, `js/art.js` Zeichnungen, `js/pets.js` Diuka und Ryžė, `js/garden.js` Gartenspiel, `js/app.js` Ansichten.
- **3D-Garten:** `pasaka.glb` (Welt), `d.glb`/`c.glb` (Diuka, Ryžė), Quellen in `blender/` (Blender-Python, three.js-Szene, esbuild). three.js: MIT-Lizenz.
- **Fremde 3D-Assets, alle CC0 1.0:** Bäume, Büsche, Pilze, Blumen, Steine aus „Stylized Nature MegaKit“ von Quaternius (quaternius.com). Skelett, Animationen und Grundkörper der Tiere aus „Free Low-Poly Animals“ von Vuena (github.com/Vuena/free-low-poly-animals-cc0), Körper, Ohren, Halsbänder und Fell umgebaut.
- **Schriften:** Baloo 2 und Figtree, SIL Open Font License.
