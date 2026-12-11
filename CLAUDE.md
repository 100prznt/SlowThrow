# SlowThrow – Hinweise für Claude

## Sprache und Stil

- Alle Dokumentation ist auf Deutsch. Sachlich, knapp, keine Annahmen als Fakten.
- Unbekannte Werte als `_offen_` kennzeichnen, nichts erfinden.
- Verzeichnis- und Dateinamen sowie Bezeichner im Code (Variablen, Funktionen) immer englisch. Der Inhalt der Dokumentation bleibt deutsch.
- Zeilenenden regelt `.gitattributes`: im Repository LF, Markdown im Arbeitsverzeichnis CRLF. Beim Bearbeiten unter Windows CRLF beibehalten (Git-Bash-`sed -i` wandelt in LF um).
- Leerzeilen ohne Leerzeichen, vor Überschriften immer eine Leerzeile.
- Im Haupt-README den Mikrocontroller nur „ATtiny“ nennen (ATtiny85 vs. ATtiny1614 noch offen).
- Danksagung/Herkunft: „Dominik & Hardi“, ATTiny Mini Stepper (Platine 552), MobaLedLib.

## Struktur

- `hardware/SlowThrowDecoder_<Variant>/` – aktuelle Decoder, je ein KiCad-Projekt (KiCad 10).
- `hardware/archive/` – abgeschlossene Prototypen, nur Referenz. Die Namensschemata (z. B. `<Projekt>_Gerber/`) gelten nur außerhalb des Archivs.
- `hardware/libs/` – gemeinsame Bibliotheken, eingebunden über `${KIPRJMOD}/../libs/…`.
- Allgemeine Bauteile kommen aus [Rca.KiCadLibs](https://github.com/100prznt/Rca.KiCadLibs) über die Pfadvariable `${RCA_LIB}`. Keine absoluten Pfade in Bibliothekstabellen.
- `tools/kicad_export/` – Skripte für Schaltplan-PDF und Platinenbilder (`export.sh <Projektordner> [Version] [--images] [--renderings]`, Lagenbilder bzw. 3D-Renderings nur mit der jeweiligen Option) sowie Produktionsdaten (`gerber.sh <Projektordner> [Version]`, nach `<Projekt>_Gerber/`). Schaltplan und Platine werden von Hand in KiCad bearbeitet.
- `tools/kicad_layout/` – Skripte zum Neuaufbau der PoC-Platine (Platzierung, GND-Vias, Routing mit Freerouting, Stitching). `layout.sh install` überschreibt die Platine im Projekt.
- `firmware/development-notes.md` – Notizen für die spätere Firmware (Core-Einstellungen, Fuses, Timing). Software-relevante Erkenntnisse dort ergänzen.
- `mechanics/cad/` – STEP- und PNG-Dateien; `docs/` – Logos und Hintergrund-Dokumente, Datenblätter in `docs/datasheets/`.

## Platinen-Layout (Regeln aus dem Review)

Gelten beim Routen, auch für Skripte in `tools/kicad_layout/`. Ziel: möglichst wenig Nacharbeit im Review.

- Nicht runde Pads (SMD-Pads, eckige THT-Pads) rechtwinklig zur Padkante anfahren: erstes Segment parallel zur Padachse, 45°-Knick erst außerhalb des Pads. Keine schrägen Abgänge direkt am Pad.
- Leiterbahnen enden in der Padmitte.
- Wo Platz ist, Abstand zu Vias und Pads über den Mindestabstand (0,2 mm) hinaus vergrößern. Engstellen nur dort, wo es nicht anders geht.
- GND nur über die Flächen mit Thermal-Stegen anbinden, keine eigenen GND-Leiterbahnen.
- Eine fertig reviewte Platine nicht durch Neugenerieren überschreiben. `layout.sh install` nur nach ausdrücklicher Freigabe.

## Versionierung der Decoder

Nur hier festgehalten – bewusst **nicht** in den READMEs beschreiben.

- Zählweise **Hauptversion.Unterversion**, Beginn bei **v1.0**.
- **Unterversion** (v1.0 → v1.1): gleiche Funktion, Footprints aktiver Bauteile unverändert – z. B. Bauteile verschoben, Bauteil mit identischem Footprint getauscht, passive oder mechanische Bauteile mit gleicher Funktion ersetzt.
- **Hauptversion** (v1.x → v2.0): neue Funktion oder neuer Footprint eines aktiven Bauteils – z. B. Treiber-IC fest verbaut statt Steckmodul, anderer Mikrocontroller oder Spannungsregler mit anderem Gehäuse, zusätzliche Funktionen.
- Die Version steht im Schriftfeld von Schaltplan und Platine, im Bestückungsdruck und in der Versionstabelle der jeweiligen README.
- Die Prototypen im Archiv haben eine eigene Zählweise (Rev A = Hardis Platine 552, Rev B v2.1 = erster eigener Prototyp), siehe `hardware/archive/README.md`.

## Lizenzen

- Firmware und Hardware: LGPL 2.1 (abgeleitet vom ATTiny Mini Stepper).
- Mechanik: CC BY-SA 4.0 (eigene Entwicklung).

## Hintergrund

- Erkenntnisse aus den Stummiforum-Threads stehen in `docs/stummiforum-threads.md` (Motorqualität, Endlagen, Vref, Maße, Programmierfallen, DKW/Dreiwegweiche). Neue Hinweise dort ergänzen und in den betroffenen READMEs verlinken.
- Forum-Anhänge sind nur mit Anmeldung sichtbar und wurden bisher nicht ausgewertet.
