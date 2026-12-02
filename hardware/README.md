# SlowThrow – Hardware
 
KiCad-Projekte der SlowThrow-DCC-Schrittmotor-Decoder.
 
## Decoder-Varianten
 
| Projekt | Weichentyp | Status |
|---|---|---|
| [`SlowThrowDecoder_CTrack`](SlowThrowDecoder_CTrack/) | Märklin-C-Gleis-Standardweichen | v1.0 – in Entwicklung |
 
Geplant: Dreiwegweiche, Doppelkreuzungsweiche.
 
Ältere Prototypen liegen im Ordner [`archiv/`](archiv/).
 
## Ordnerstruktur
 
```
hardware/
├── archiv/                     # abgeschlossene Prototypen
├── libs/                       # gemeinsame Symbole, Footprints, 3D-Modelle
│                               #   (z. B. Platinenumriss C-Gleis-Weiche)
└── SlowThrowDecoder_<Variante>/
    ├── SlowThrowDecoder_<Variante>.kicad_pro
    ├── SlowThrowDecoder_<Variante>.kicad_sch
    ├── SlowThrowDecoder_<Variante>.kicad_pcb
    ├── SlowThrowDecoder_<Variante>_Gerber/   # Produktionsdaten
    └── README.md
```
 
Jede Decoder-Variante ist ein eigenes KiCad-Projekt. Die gemeinsamen Bibliotheken in `libs/` werden in den projektspezifischen Symbol- und Footprint-Tabellen relativ zum Projektordner eingebunden: `${KIPRJMOD}/../libs/…`
 
## Versionierung
 
Die Decoder werden mit **Hauptversion.Unterversion** gezählt und beginnen bei **v1.0**.
 
| Änderung | Zählt hoch | Beispiele |
|---|---|---|
| **Klein** – gleiche Funktion, Footprints aktiver Bauteile unverändert | Unterversion (v1.0 → v1.1) | Bauteile verschoben, Bauteil mit identischem Footprint getauscht, passive oder mechanische Bauteile mit gleicher Funktion ersetzt |
| **Groß** – neue Funktion oder neuer Footprint eines aktiven Bauteils | Hauptversion (v1.x → v2.0) | Treiber-IC fest verbaut statt Steckmodul, anderer Mikrocontroller oder Spannungsregler mit anderem Gehäuse, zusätzliche Funktionen |
 
Die Version steht im Schriftfeld von Schaltplan und Platine, im Bestückungsdruck und in der Revisionstabelle der jeweiligen README.
 
Die Prototypen im [`archiv/`](archiv/) folgen noch einer eigenen Zählweise (siehe dort).
 
## Neue Variante anlegen
 
1. Ordner `SlowThrowDecoder_<Variante>/` anlegen
2. KiCad-Projekt mit gleichem Namen darin erstellen
3. Bibliotheken aus `libs/` mit relativem Pfad in die Projekt-Bibliothekstabellen eintragen
4. `README.md` anlegen und die Variante in die Tabelle oben eintragen
## Werkzeuge
 
- KiCad (Version siehe Projektdateien)
- [Rca.KiCadLibs](https://github.com/100prznt/Rca.KiCadLibs) – allgemeine Symbol- und Footprint-Bibliotheken (`rca_*`), die die Decoder-Projekte zusätzlich zu `libs/` verwenden. Sie werden über die KiCad-Pfadvariable `${RCA_LIB}` eingebunden; wie man das Repo klont und die Variable anlegt, steht im README dort. Ohne die Variable meldet KiCad beim Öffnen fehlende Bibliotheken.
## Lizenz
 
[GNU LGPL 2.1](../LICENSE) – abgeleitet vom ATTiny Mini Stepper (Platine 552) aus der [MobaLedLib](https://github.com/Hardi-St/MobaLedLib_Docu), © 2021 Hardi Stengelin.
 
