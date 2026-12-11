# SlowThrow – Hardware

KiCad-Projekte der SlowThrow-DCC-Schrittmotor-Decoder.

## Decoder-Varianten

| Projekt | Weichentyp | Status |
|---|---|---|
| [`SlowThrowDecoder_CTrack`](SlowThrowDecoder_CTrack/) | Märklin-C-Gleis-Standardweichen | v1.0 – in Entwicklung |
| [`SlowThrowDecoder_PoC`](SlowThrowDecoder_PoC/) | Testplatine (Proof of Concept für CTrack v1.0) | v1.0 – Layout fertig, bestellt |

Geplant: Dreiwegweiche, Doppelkreuzungsweiche. Beide gelten als schwierig: Bei der schlanken DKW reicht der Ausschnitt für die Stellstange nicht, bei Dreiwegweichen wurden Kurzschlüsse und Kontaktprobleme berichtet (siehe [Auswertung der Stummiforum-Threads](../docs/stummiforum-threads.md#8-dreiwegweiche-und-dkw)). Sie werden erst nach der Standardweiche angegangen.

Ältere Prototypen liegen im Ordner [`archive/`](archive/).

## Ordnerstruktur

```
hardware/
├── archive/                    # abgeschlossene Prototypen
├── libs/                       # gemeinsame Symbole, Footprints, 3D-Modelle
│                               #   (z. B. Platinenumriss C-Gleis-Weiche)
└── SlowThrowDecoder_<Variant>/
    ├── SlowThrowDecoder_<Variant>.kicad_pro
    ├── SlowThrowDecoder_<Variant>.kicad_sch
    ├── SlowThrowDecoder_<Variant>.kicad_pcb
    ├── SlowThrowDecoder_<Variant>_Gerber/   # Produktionsdaten
    └── README.md
```

Jede Decoder-Variante ist ein eigenes KiCad-Projekt. Die gemeinsamen Bibliotheken in `libs/` werden in den projektspezifischen Symbol- und Footprint-Tabellen relativ zum Projektordner eingebunden: `${KIPRJMOD}/../libs/…`

## Neue Variante anlegen

1. Ordner `SlowThrowDecoder_<Variant>/` anlegen
2. KiCad-Projekt mit gleichem Namen darin erstellen
3. Bibliotheken aus `libs/` mit relativem Pfad in die Projekt-Bibliothekstabellen eintragen
4. `README.md` anlegen und die Variante in die Tabelle oben eintragen

## Werkzeuge

- KiCad (Version siehe Projektdateien)
- [Rca.KiCadLibs](https://github.com/100prznt/Rca.KiCadLibs) – allgemeine Symbol- und Footprint-Bibliotheken (`rca_*`), die die Decoder-Projekte zusätzlich zu `libs/` verwenden. Sie werden über die KiCad-Pfadvariable `${RCA_LIB}` eingebunden; wie man das Repo klont und die Variable anlegt, steht im README dort. Ohne die Variable meldet KiCad beim Öffnen fehlende Bibliotheken.

## Lizenz

[GNU LGPL 2.1](../LICENSE) – abgeleitet vom ATTiny Mini Stepper (Platine 552) aus der [MobaLedLib](https://github.com/Hardi-St/MobaLedLib_Docu), © 2021 Dominik und Hardi Stengelin.

