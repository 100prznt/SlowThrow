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
- Endlagen: mechanisch; die Firmware fährt bei jedem Stellvorgang den vollen Weg

### Mini-Linear-Stepper

![CAD-Modell des Mini-Linear-Steppers](cad/MicroStepper.png)

CAD-Daten: [`cad/MicroStepper.step`](cad/MicroStepper.step)

## Wichtige Maße

| Parameter | Wert |
|---|---|
| Hub der Stellschwelle (C-Gleis) | _offen_ |
| Hub des Steppers | _offen_ |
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
| 1 | Federstahldraht | Durchmesser _offen_ |
| _offen_ | Schrauben | |

## Lizenz

[CC BY-SA 4.0](LICENSE) – Namensnennung, Weitergabe unter gleichen Bedingungen.
