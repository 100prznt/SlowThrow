# kicad_export – Schaltplan-PDF und Platinenbilder

Erzeugt aus einem KiCad-Projekt das Schaltplan-PDF und Bilder der Platine für die README.

## Voraussetzungen

- KiCad 10 mit `kicad-cli`
- `pdftoppm` (poppler-utils)
- Python mit Pillow

## Aufruf

```bash
tools/kicad_export/export.sh hardware/SlowThrowDecoder_PoC v1.0
```

Schreibt in den Projektordner:

- `<Projekt>_<Version>_schematics.pdf`
- `<Projekt>_top.png` – Oberseite (F.Cu, F.SilkS, F.Mask, Edge.Cuts)
- `<Projekt>_bottom.png` – Unterseite, gespiegelt (von unten gesehen)

Ohne Versionsangabe gilt `v1.0`. Bei einer neuen Version das alte PDF von Hand entfernen.

## Dateien

| Datei | Inhalt |
|---|---|
| `export.sh` | Ablauf: PDF und beide Bilder |
| `render.sh` | Lagen einer Platine als PNG, auf den Platinenumriss zugeschnitten: `render.sh <board.kicad_pcb> <Lagen> <out.png> [dpi] [--mirror]` |
