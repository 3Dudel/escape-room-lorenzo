# Lorenzo und die Klosterküche

Ein offline spielbares, deutsches Point-and-Click-Abenteuer zu Shakespeares *Romeo und Julia*. Hilf Bruder Lorenzo in seiner verwinkelten, nächtlichen Klosterküche, fünf Zutaten für Julias Schlaftrank zu finden.

## Spielen

`index.html` in einem modernen Browser öffnen. Das Spiel beginnt mit vier kurzen, antippbaren Erzählkarten. Ziehe oder wische über die Küche, nutze die Pfeile oder die Tastaturpfeile. Gegenstände lassen sich direkt antippen; fünf Symbole zeigen den Fortschritt. „Hinweis“ springt zur nächsten gesuchten Zutat. Im URL-Modus `?debug` werden die Hotspot-Flächen zur Kontrolle sichtbar.

Das Panorama ist eine eigens gezeichnete, breite SVG-Küche. Sie enthält zahlreiche Gegenstände, die beim Antippen Lorenzos kurze Kommentare auslösen. Die fünf Zutaten sind Salz, Schwefel, Mohn, Kaktusblüte und Papaya-Nektar. Jede öffnet ihr eigenes Rätsel: Figuren zuordnen, Zitate Szenen zuordnen, Ereignisse per Ziehen ordnen sowie zwei Inhaltsfragen. Falsche Antworten geben einen Hinweis und können erneut versucht werden. Nach jeder Lösung erinnert sich Lorenzo an einen weiteren Teil der Geschichte; den Schlaftrank-Plan erfährt man erst am Ende.

## Dateien

- `index.html` – Spiel, Story, Rätsel und Interaktionen; ohne externe Abhängigkeiten.
- `images/kueche.svg` – 3000 × 1000 handgezeichnetes Panorama mit warmer Feuerbeleuchtung und kühlen Nachtschatten.
- `images/lorenzo.svg` – Charakter-Sprite von Bruder Lorenzo.

Das Spiel benötigt weder Internetverbindung noch Bibliotheken, Webfonts oder externe Ressourcen. Hotspots sind unabhängige DOM-Schaltflächen, über Prozentkoordinaten am Panorama ausgerichtet; beim Ziehen der Ansicht wird kein Pointer-Capture vor einer Bewegung über acht Pixel gesetzt.
