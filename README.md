# Moterų pasaulis

Statische Web-App (HTML/CSS/JS, kein Build nötig; einziges Fremdpaket ist three.js, fertig gebündelt in `js/sodas3d.js`).

- **Hosten:** Ordnerinhalt auf einen beliebigen HTTPS-Webspace legen (z. B. GitHub Pages, Netlify Drop). Danach ist sie als App installierbar und läuft offline. PIN und Benachrichtigungen brauchen HTTPS.
- **Lokal testen:** `python3 -m http.server` im Ordner, dann `http://localhost:8000`.
- **Update:** nach Änderungen in `sw.js` die Version (`mp-12` usw.) erhöhen, sonst zeigt der Cache die alte Fassung. Schlüssel `mp.data` und `mp.du` nicht umbenennen, dort liegen die Einträge.
- **Dateien:** `js/data-*.js` Texte, `js/store.js` Speicher und Verschlüsselung, `js/cycle.js` Zyklusrechnung, `js/art.js` Zeichnungen, `js/pets.js` Diuka und Ryžė, `js/garden.js` Gartenspiel, `js/magija.js` Lichtshow, Kameras, Aufgaben für Vika, Foto, Spieluhr, `js/app.js` Ansichten.
- **3D-Garten:** `pasaka.glb` (Welt), `v.glb` (Viktorija), `d.glb`/`c.glb` (Diuka, Ryžė), `u.glb`/`o.glb` (Einhorn, Eule), `geles.glb` (eigene Blumen), `augalai.glb` (Pflanzen), Quellen in `blender/` (Blender-Python, three.js-Szene, esbuild). three.js: MIT-Lizenz.
- **Fremde 3D-Assets, alle CC0 1.0:** Bäume, Büsche, Pilze, Blumen, Steine aus „Stylized Nature MegaKit“ von Quaternius (quaternius.com). Skelett, Animationen und Grundkörper der Tiere aus „Free Low-Poly Animals“ von Vuena (github.com/Vuena/free-low-poly-animals-cc0), Körper, Ohren, Halsbänder und Fell umgebaut; Einhorn auf Basis eines Pferdes von Quaternius („Farm Animals“). Rosenbusch, Glyzinie, Ahorn, Jasmin, Efeu, Nestfarn, Hosta und Lampenputzergras aus „horrd-garden“ (github.com/naurunnahansa/horrd-garden), stark vereinfacht. Viktorijas Grundkörper aus MakeHuman/CharacterCreator-Ausgabe (CC0), Gesicht, Haare und Kleidung nach den eigenen Vorlagen; Bewegungen aus der „Universal Animation Library“ von Quaternius.
- **Schriften:** Baloo 2 und Figtree, SIL Open Font License.
