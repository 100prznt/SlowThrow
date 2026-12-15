# SlowThrow – Mechanik

3D-gedruckte Aufnahme für einen Mini-Linear-Schrittmotor zum Antrieb von Märklin-C-Gleis-Weichen.

> **Status:** In Konstruktion

## Ordner

| Ordner | Inhalt |
|---|---|
| `cad/` | Fusion-360-Quelldateien (`.f3d`) und STEP-Export |
| `print/` | Druckfertige Dateien (`.stl` / `.3mf`) |

## Konzept

- Antrieb: 15-mm-Mini-Linear-Stepper mit M3-Spindel und Schlitten (selbsthemmend – hält die Stellung ohne Strom)
- Einbau: _offen_ (im Antriebsschacht der C-Gleis-Weiche oder unter der Anlagenplatte)
- Kopplung: Federdraht zwischen Schlitten und Stellschwelle – gleicht Toleranzen aus und drückt die Zunge an die Backenschiene
- Endlagen: mechanisch; die Firmware fährt bei jedem Stellvorgang den vollen Weg. Im Forum wird berichtet, dass der Motor dabei hängen bleiben kann – eine Endlagenerkennung ist für die neue Platine in Prüfung.

### Hinweise aus dem Stummiforum

Erfahrungen anderer Nachbauer, Details in der [Auswertung der Stummiforum-Threads](../docs/stummiforum-threads.md):

- **Motorqualität:** Etwa jeder zehnte Motor ist schon neu defekt, eine Charge hatte 52 % Ausschuss (verbogene Gehäuse, abgebrochene Kontakte, schwergängig). Motoren vor dem Einbau einzeln prüfen und Ersatz einplanen.
- **Motordrähte:** Das Anlöten gilt als schwierigster Schritt. Die Aufnahme sollte die Anschlussdrähte zugentlasten.
- **Kopplung:** Federstahldraht 0,5 mm war unter Last zu schwergängig; andere verwenden 0,5-mm-Messingdraht. Das Gestänge muss leichtgängig sein.
- **Hub:** Für den vollen Hub wurde der Mitnehmer um ca. 1,5 mm gekürzt.
- **Bauraum:** Bei der Linksweiche musste etwas Kunststoff weggefräst werden.

### Mini-Linear-Stepper

![CAD-Modell des Mini-Linear-Steppers](cad/MicroStepper.png)

CAD-Daten: [`cad/MicroStepper.step`](cad/MicroStepper.step)

| Maß | Wert |
|---|---|
| Gesamtlänge (Motor bis Rahmenende) | 29,5 mm |
| Durchmesser Motor | 4,5 mm |
| Durchmesser Getriebe-/Lagerteil | 4,25 mm |
| Breite Rahmen (Befestigungslöcher) | 6 mm |
| Abstand Befestigungslöcher (Längsrichtung) | 17,5 mm |
| Anschluss | Flexleiter (Kontaktzahl _offen_) |

Maße laut Händlerfoto, nicht selbst nachgemessen. Nennstrom und Schritte pro Umdrehung: _offen_.

## Wichtige Maße

| Parameter | Wert |
|---|---|
| Hub der Stellschwelle (C-Gleis) | _offen_ |
| Hub des Steppers | _offen_ |
| Lichte Höhe unter dem C-Gleis | ca. 6 mm (laut Stummiforum) |
| Befestigungslöcher der Platine | siehe [`hardware/SlowThrowDecoder_CTrack`](../hardware/SlowThrowDecoder_CTrack/) |

## Druckeinstellungen

| Parameter | Wert |
|---|---|
| Material | _offen_ |
| Schichthöhe | _offen_ |
| Füllung | _offen_ |
| Stützstrukturen | _offen_ |

## Montage

1. _offen_

## Stückliste

| Anzahl | Teil | Hinweis |
|---|---|---|
| 1 | Mini-Linear-Stepper 15 mm, M3-Spindel | |
| 1 | Gedruckte Aufnahme | `print/` |
| 1 | Federstahl- oder Messingdraht | Durchmesser _offen_ (im Forum: 0,5 mm, Federstahl dabei teils zu steif) |
| _offen_ | Schrauben | |

## Lizenz

[CC BY-SA 4.0](LICENSE) – Namensnennung, Weitergabe unter gleichen Bedingungen.
