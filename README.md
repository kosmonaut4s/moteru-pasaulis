# Moterų pasaulis

Statische Web-App (HTML/CSS/JS, keine Abhängigkeiten, kein Build).

- **Hosten:** Ordnerinhalt auf einen beliebigen HTTPS-Webspace legen (z. B. GitHub Pages, Netlify Drop). Danach ist sie als App installierbar und läuft offline. PIN und Benachrichtigungen brauchen HTTPS.
- **Lokal testen:** `python3 -m http.server` im Ordner, dann `http://localhost:8000`.
- **Update:** nach Änderungen in `sw.js` die Version (`mp-3` usw.) erhöhen, sonst zeigt der Cache die alte Fassung. Schlüssel `mp.data` und `mp.du` nicht umbenennen, dort liegen die Einträge.
- **Dateien:** `js/data-*.js` Texte, `js/store.js` Speicher und Verschlüsselung, `js/cycle.js` Zyklusrechnung, `js/art.js` Zeichnungen, `js/app.js` Ansichten.
- **Schriften:** Baloo 2 und Figtree, SIL Open Font License.
