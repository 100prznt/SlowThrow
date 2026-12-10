# kicad_layout – Platinenaufbau der PoC-Testplatine per Skript

Baut die Platine von [`hardware/SlowThrowDecoder_PoC`](../../hardware/SlowThrowDecoder_PoC/) aus dem Schaltplan neu auf. Die Bauteile werden fest platziert und mit [Freerouting](https://github.com/freerouting/freerouting) geroutet. Die GND-Anbindung folgt TI SCAA082 „High-Speed Layout Guidelines“. Der Schaltplan wird nicht verändert.

## Voraussetzungen

- KiCad 10 mit `kicad-cli` und dem Python-Modul `pcbnew` (unter Linux mit dem System-Python)
- Java 21 für Freerouting 2.1.0. Die JAR-Datei wird beim ersten Lauf nach `build/` geladen.
- Umgebungsvariablen:
  - `RCA_LIB`: Klon von [Rca.KiCadLibs](https://github.com/100prznt/Rca.KiCadLibs)
  - optional `FREEROUTING_JAR` (Pfad zur JAR), `ROUTING_PASSES` (Standard `30 45 60 100`), `KICAD10_FOOTPRINT_DIR`

## Aufruf

```bash
./layout.sh
```

Baut die Platine in `build/` und routet sie mehrmals parallel, je Lauf mit anderer Durchgangszahl. Freerouting liefert jedes Mal ein anderes Ergebnis. Übernommen wird der Lauf mit den wenigsten offenen Verbindungen und DRC-Fehlern. Er liegt danach in `build/best.kicad_pcb`.

```bash
./layout.sh install
```

Übernimmt das Ergebnis zusätzlich ins Projekt, setzt die Netzklassen in der `.kicad_pro` und prüft DRC mit Schaltplan-Abgleich. Die Bilder danach mit [`tools/kicad_export/export.sh`](../kicad_export/) erzeugen.

**Achtung:** `install` überschreibt die Platine im Projekt. Änderungen, die von Hand in KiCad gemacht wurden, gehen dabei verloren. Vor `install` das Ergebnis in `build/best.kicad_pcb` prüfen.

## Ablauf

1. Netzliste aus dem Schaltplan, Footprints laut `placement.py` setzen, Umriss, Befestigungsbohrungen, Texte und Tabellen (`build_pcb.py`)
2. Netzklassen in die `.kicad_pro` schreiben (`netclasses.py`)
3. Je zwei GND-Vias an den GND-Pads der 2-poligen SMD-Bauteile, Brücken von den GND-Pins des TMC2226 zum Exposed Pad (`pre_vias.py`)
4. DSN-Export für Freerouting. Das GND-Netz wird entfernt, weil GND nur über die Flächen angebunden wird. GND-Vias und -Brücken werden zu Sperrflächen, die Netzklassen Power und Motor werden nachgetragen (`strip_gnd.py`).
5. Routing, SES-Import, GND-Flächen, hängende Leiterbahnenden entfernen, GND-Vias wieder einsetzen (`route.sh`, `finish_pcb.py`, `add_back.py`)
6. Stitching-Vias im 5-mm-Raster. Vias, die die DRC verletzen oder keine Verbindung zur Fläche haben, werden wieder entfernt (`post_vias.py`).

## Dateien

| Datei | Inhalt |
|---|---|
| `layout.sh` | Gesamtablauf |
| `route.sh` | Ein Freerouting-Lauf mit Import und DRC |
| `placement.py` | Platinengröße, Positionen und Drehung der Bauteile, Texte im Bestückungsdruck, Tabellen der Rückseite |
| `build_pcb.py` | Platine aus Netzliste und Platzierung |
| `netclasses.py` | Netzklassen Default, Power, Motor, GND |
| `vias.py` | GND-Vias an Kondensatoren, Stitching-Raster, DRC-Filter |
| `pre_vias.py`, `post_vias.py` | GND-Vias vor und nach dem Routing |
| `strip_gnd.py` | DSN für Freerouting anpassen |
| `finish_pcb.py`, `add_back.py` | Routing übernehmen, GND-Flächen, GND-Vias und -Brücken |
| `install.py` | Ins Projekt übernehmen |
| `silk.py`, `fix_fields.py` | Referenzen kollisionsfrei setzen, Felder an den Schaltplan angleichen |
| `netlist.py`, `sexp.py`, `paths.py` | Netzliste lesen, Pfade |

## Bekannte Einschränkungen

- Wenn kein Platz ist, blendet `silk.py` Referenzen aus. Welche das sind, gibt das Skript beim Lauf aus.
- Die Bauteilpositionen sind auf die aktuelle Schaltung zugeschnitten. Neue Bauteile im Schaltplan brauchen einen Eintrag in `placement.py`, sonst bricht `build_pcb.py` ab.
- Die Regeln aus dem Review (siehe `CLAUDE.md`, Abschnitt „Platinen-Layout“) setzt Freerouting nicht selbst um: Pads werden teils schräg angefahren, Abstände bleiben oft beim Minimum. Das muss eine Nachbearbeitung nach dem Routing übernehmen; sie ist noch nicht umgesetzt.
- Die Änderungen aus dem Review der bestellten Platine (Commit 7a61934) sind nicht in `placement.py` übernommen: Beschriftung „TRACK“ statt „GLEIS“, SlowThrow-Logo mit Schriftzug „PoC - ATtiny1614 w/ TMC2226“ vorne rechts, RCA-Logo entfernt, Jumper-Tabelle auf der Rückseite gedreht, Versionstext verschoben. Ein Neuaufbau würde sie zurücksetzen.
