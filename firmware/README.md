# SlowThrow – Firmware

ATtiny85-Firmware für den SlowThrow-Decoder: DCC-Zubehördecoder mit Step/Dir-Ausgang für ein Schrittmotor-Treibermodul.

Abgeleitet von [ATTiny_Mini_Stepper](https://github.com/Hardi-St/MobaLedLib_Docu/tree/master/Quelldateien/ATTiny_Mini_Stepper) von Hardi Stengelin (MobaLedLib), Lizenz **GNU LGPL 2.1**.

Notizen für die künftige Firmware v1.0 mit ATtiny1614 (Fuses, Core-Einstellungen, Timing): [entwicklungsnotizen.md](entwicklungsnotizen.md).

## Voraussetzungen

- Arduino IDE
- Board-Paket [ATTinyCore](https://github.com/SpenceKonde/ATTinyCore)
- Bibliothek [NmraDcc](https://github.com/mrrwa/NmraDcc)
- ISP-Programmer (z. B. Arduino as ISP, TinyUniProg)

## Einstellungen in der Arduino IDE

| Einstellung | Wert |
|---|---|
| Board | ATtiny25/45/85 (No bootloader) |
| Chip | ATtiny85 |
| Clock | 8 MHz (internal) |
| Timer 1 Clock | CPU (CPU frequency) |
| LTO | Enabled |
| millis()/micros() | Enabled |
| Save EEPROM | EEPROM retained |
| B.O.D. Level | B.O.D. Enabled (2.7 V) |
| Programmer | Arduino as ISP |

**Wichtig:** Einmal „Bootloader brennen“ ausführen, damit die Fuses (Takt, BOD, EEPROM erhalten) geschrieben werden – und zwar **vor** dem Hochladen des Sketches, denn „Bootloader brennen“ überschreibt den Sketch. NmraDcc funktioniert nur, wenn der Takt in der IDE zu den Fuses passt.

Fuses: `lfuse = 0xE2`, `hfuse = 0xD5`

Bei 8 MHz ist der DCC-Interrupt so lang wie ein DCC-Halbbit (statische Analyse, siehe [CTrack-Decoder, Laufzeit des DCC-Interrupts](../hardware/SlowThrowDecoder_CTrack/README.md#laufzeit-des-dcc-interrupts)). Gelegentlich verlorene DCC-Pakete sind daher möglich.

## Konfiguration

Einstellungen beim Kompilieren im Sketch:

| Define | Standard | Beschreibung |
|---|---|---|
| `MOVE_TIME` | 3000 | Stellzeit in ms (min. ca. 1000 beim Mini-Stepper) |
| `STEPS_TOTAL` | 1280 | Vollschritte für den gesamten Weg |
| `MODE` | 8 | Mikroschritt – muss zu den Jumpern am Treiber passen |
| `STORE_LED_TO_EEPOM` | 1 | LED-Zustand nach dem Einschalten wiederherstellen |
| `ADDR_STEP` / `ADDR_LED` | 1 / 2 | Standard-DCC-Adressen (EEPROM leer) |

## Pinbelegung (ATtiny85)

| Pin | Port | Funktion |
|---|---|---|
| 2 | PB3 | ENABLE des Treibers (aktiv low) |
| 3 | PB4 | LED-Ausgang |
| 5 | PB0 | DIR / PROG-Jumper (gemeinsam genutzt, Open Collector) |
| 6 | PB1 | STEP |
| 7 | PB2 | DCC-Eingang (INT0) |

## DCC-Adresse anlernen

1. Sicherstellen, dass keine DCC-Weichenbefehle gesendet werden
2. PROG und P_GND verbinden
3. Einschalten und die Brücke innerhalb von 3 Sekunden lösen → LED blinkt schnell
4. Weichenbefehl für den Stepper senden (z. B. DCC-EX: `<a 5 1>`)
   - Rot = normale Richtung, Grün = umgekehrt
   - LED blinkt langsam
5. Weichenbefehl für den LED-Ausgang senden
   - Rot = normal, Grün = invertiert
   - Programmierung beendet

Die PROG-Pins reagieren schon auf eine Berührung mit dem Finger. Nach dem Anlernen hilft ein Streifen Klebeband über den Pins gegen versehentliches Umprogrammieren.

Wird nach Schritt 4 der Taster an PROG gedrückt, können Stepper und LED dieselbe Adresse verwenden (LED als Stellungsanzeige).

## Handbetrieb

- Kurz an PROG tasten (~0,5 s): Weiche umstellen
- Lang drücken (~3 s): LED umschalten

## Änderungen gegenüber dem Original

| Datum | Änderung |
|---|---|
| – | bisher keine |

## Lizenz

[GNU LGPL 2.1](../LICENSE) – siehe auch den Kopf der Quelldatei. Original © 2021 Hardi Stengelin.
