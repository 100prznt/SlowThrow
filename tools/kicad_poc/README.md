# kicad_poc – Skripte für Schaltplan und Platine der PoC-Testplatine

Erzeugen das KiCad-Projekt [`hardware/SlowThrowDecoder_PoC`](../../hardware/SlowThrowDecoder_PoC/) per Skript: Schaltplan aus der RCA-Projektvorlage, Platine mit fester Platzierung, Routing mit [Freerouting](https://github.com/freerouting/freerouting).

## Voraussetzungen

- KiCad 10 mit `kicad-cli` und Python-Modul `pcbnew` (unter Linux mit dem System-Python)
- Java 21 für Freerouting 2.1.0; die JAR-Datei wird beim ersten Lauf nach `build/` geladen
- `pdftoppm` (poppler-utils) und Pillow für die Bilder
- Umgebungsvariablen:
  - `RCA_LIB` – Klon von Rca.KiCadLibs
  - `RCA_TEMPLATES` – Klon von Rca.KiCadTemplates
  - optional `FREEROUTING_JAR`, `KICAD10_SYMBOL_DIR`, `KICAD10_FOOTPRINT_DIR`
- Für eine vollständige ERC-Prüfung globale Bibliothekstabellen in `~/.config/kicad/10.0/` (z. B. aus der Projektvorlage kopiert)

## Aufruf

```bash
./make_all.sh
```

Erzeugt Schaltplan, Netzliste und geroutete Platine in `build/` und prüft dabei ERC, Netzliste und offene Verbindungen.

```bash
./make_all.sh install
```

Übernimmt zusätzlich Schaltplan und Platine ins Projekt, setzt die Netzklassen in der `.kicad_pro`, prüft DRC mit Schaltplan-Abgleich und erzeugt das Schaltplan-PDF sowie die Bilder `SlowThrowDecoder_PoC_top.png` und `_bottom.png`.

```bash
./make_all.sh render
```

Erzeugt nur die Bilder aus dem bestehenden Projekt.

**Achtung:** `install` überschreibt Schaltplan und Platine im Projekt. Änderungen, die von Hand in KiCad gemacht wurden, gehen dabei verloren. Freerouting liefert bei jedem Lauf ein anderes Routing; nicht jeder Lauf ist vollständig, deshalb versucht das Skript es mehrmals.

## Dateien

| Datei | Inhalt |
|---|---|
| `make_all.sh` | Ablauf aller Schritte |
| `gen_schematic.py` | Schaltplan: Bauteile, Werte, Footprints, Netze, Texte; schreibt die erwarteten Pin-Netze nach `*.expect.json` |
| `check_netlist.py` | Vergleicht die exportierte Netzliste mit `*.expect.json` |
| `placement.py` | Platinengröße, Platzierung der Bauteile, Texte im Bestückungsdruck, Logos |
| `build_pcb.py` | Platine aus Netzliste und Platzierung: Footprints, Umriss, Befestigungslöcher, Texte |
| `silk.py` | Setzt die Referenzen im Bestückungsdruck kollisionsfrei |
| `fix_fields.py` | Gleicht Felder der Footprints an den Schaltplan an (Datasheet, Description, Blatt) |
| `netclasses.py` | Netzklassen und Regeln in der `.kicad_pro` (Default 0,25 mm; Power und Motor 0,4 mm; Abstand 0,15 mm) |
| `finish_pcb.py` | Routing einlesen, doppelte und hängende Leiterbahnen entfernen, GND-Flächen, Schriftfeld |
| `render.sh` | Lagen als PNG |
| `gen_symbols.py` | Symbole ATtiny1614-SS und TMC2226-SA für Rca.KiCadLibs (nicht Teil von `make_all.sh`) |
| `sexp.py`, `libs.py`, `netlist.py`, `paths.py` | Hilfsfunktionen: S-Expressions, Symbolbibliotheken, Netzliste, Pfade |
