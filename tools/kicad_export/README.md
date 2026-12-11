# kicad_export – Schaltplan-PDF, Platinenbilder und Gerber

Erzeugt aus einem KiCad-Projekt das Schaltplan-PDF, Bilder der Platine für die README und die Produktionsdaten.

## Voraussetzungen

- KiCad 10 mit `kicad-cli`
- `pdftoppm` (poppler-utils) und Python mit Pillow (nur für `--images`)
- `zip` (nur für `gerber.sh`)

## Aufruf

```bash
tools/kicad_export/export.sh hardware/SlowThrowDecoder_PoC v1.0 [--images]
```

Schreibt in den Projektordner:

- `<Projekt>_<Version>_schematics.pdf`

Mit `--images` zusätzlich:

- `<Projekt>_top.png` – Oberseite (F.Cu, F.SilkS, F.Mask, Edge.Cuts)
- `<Projekt>_bottom.png` – Unterseite, gespiegelt (von unten gesehen)

Ohne Versionsangabe gilt `v1.0`. Bei einer neuen Version das alte PDF von Hand entfernen.

## Produktionsdaten

```bash
tools/kicad_export/gerber.sh hardware/SlowThrowDecoder_PoC v1.0
```

Prüft die Platine zuerst per DRC mit Abgleich gegen den Schaltplan und bricht bei Fehlern ab. Schreibt dann nach `<Projekt>_Gerber/` im Projektordner:

- Gerber X2 aller Lagen nach den Plot-Einstellungen der Platine (Kupfer, Lötstopp, Paste, Bestückungsdruck, Kontur)
- `<Projekt>-PTH.drl`, `<Projekt>-NPTH.drl` – Excellon, mm, durchkontaktiert und nicht durchkontaktiert getrennt
- `<Projekt>-job.gbrjob` – Gerber-Jobdatei
- `<Projekt>_<Version>.zip` – alle Dateien gepackt für den Upload beim Hersteller

Vorhandene Gerber-, Bohr- und ZIP-Dateien im Ordner werden vorher gelöscht. Bei einer neuen Version ersetzt das Skript also die alten Produktionsdaten; der bestellte Stand bleibt über Git erreichbar.

## Dateien

| Datei | Inhalt |
|---|---|
| `export.sh` | Ablauf: PDF, mit `--images` auch beide Bilder |
| `gerber.sh` | DRC, Gerber, Bohrdaten und ZIP |
| `render.sh` | Lagen einer Platine als PNG, auf den Platinenumriss zugeschnitten: `render.sh <board.kicad_pcb> <Lagen> <out.png> [dpi] [--mirror]` |
