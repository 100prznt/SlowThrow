# SlowThrow – Hardware

KiCad-Projekte der SlowThrow-DCC-Schrittmotor-Decoder.

## Decoder-Varianten

| Projekt | Weichentyp | Status |
|---|---|---|
| [`SlowThrowDecoder_CTrack`](SlowThrowDecoder_CTrack/) | Märklin-C-Gleis-Standardweichen | Rev A – Prototyp |

Geplant: Dreiwegweiche, Doppelkreuzungsweiche.

## Ordnerstruktur

```
hardware/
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

## Neue Variante anlegen

1. Ordner `SlowThrowDecoder_<Variante>/` anlegen
2. KiCad-Projekt mit gleichem Namen darin erstellen
3. Bibliotheken aus `libs/` mit relativem Pfad in die Projekt-Bibliothekstabellen eintragen
4. `README.md` anlegen und die Variante in die Tabelle oben eintragen

## Werkzeuge

- KiCad (Version siehe Projektdateien)

## Lizenz

[GNU LGPL 2.1](../LICENSE) – abgeleitet vom ATTiny Mini Stepper (Platine 552) aus der [MobaLedLib](https://github.com/Hardi-St/MobaLedLib_Docu), © 2021 Hardi Stengelin.
