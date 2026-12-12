# SlowThrow – Firmware

ATtiny85-Firmware für den SlowThrow-Decoder: DCC-Zubehördecoder mit Step/Dir-Ausgang für ein Schrittmotor-Treibermodul.

Abgeleitet von [ATTiny_Mini_Stepper](https://github.com/Hardi-St/MobaLedLib_Docu/tree/master/Quelldateien/ATTiny_Mini_Stepper) von Hardi Stengelin (MobaLedLib), Lizenz **GNU LGPL 2.1**.

Notizen für die künftige Firmware v1.0 mit ATtiny1614 (Fuses, Core-Einstellungen, Timing): [development-notes.md](development-notes.md).

## Voraussetzungen

- Arduino IDE
- Board-Paket [ATTinyCore](https://github.com/SpenceKonde/ATTinyCore), Boardverwalter-URL `http://drazzy.com/package_drazzy.com_index.json` (laut [Installationsanleitung](https://github.com/SpenceKonde/ATTinyCore/blob/master/Installation.md); bei Zertifikats- oder Installationsfehlern siehe Arduino-Forum)
- Bibliothek [NmraDcc](https://github.com/mrrwa/NmraDcc)
- ISP-Programmer (z. B. AVRISP mkII, Arduino as ISP, TinyUniProg), Anschluss siehe [Programmieren über X4](#programmieren-über-x4)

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
| Programmer | AVRISP mkII bzw. Arduino as ISP |

**Wichtig:** Einmal „Bootloader brennen“ ausführen, damit die Fuses (Takt, BOD, EEPROM erhalten) geschrieben werden – und zwar **vor** dem Hochladen des Sketches, denn „Bootloader brennen“ überschreibt den Sketch. NmraDcc funktioniert nur, wenn der Takt in der IDE zu den Fuses passt.

Fuses: `lfuse = 0xE2`, `hfuse = 0xD5`

Bei 8 MHz ist der DCC-Interrupt so lang wie ein DCC-Halbbit (statische Analyse, siehe [CTrack-Decoder, Laufzeit des DCC-Interrupts](../hardware/SlowThrowDecoder_CTrack/README.md#laufzeit-des-dcc-interrupts)). Gelegentlich verlorene DCC-Pakete sind daher möglich.

## Programmieren über X4

Gilt für den Prototyp [TurnoutDecoder Rev B v2.1](../hardware/archive/README.md#programmieranschluss-x4). Der ATtiny85 wird auf der Platine über das 2×4-Lötfeld X4 (Unterseite) per ISP programmiert. Belegung und Adapter vom 6-poligen ISP-Stecker über das 10-polige Flachbandkabel am Wannenstecker auf X4: [ISP-Adapter (PDF)](../hardware/archive/TurnoutDecoder/ATTiny_Mini_Stepper_v2.1_isp_adapter.pdf). Die Belegung am Wannenstecker ist kein ISP-10-Standard – keinen Programmer mit 10-poligem ISP-Kabel (z. B. USBasp) direkt aufstecken.

| ISP-Stecker | Signal | X4-Pad | ATtiny85-Pin |
|---|---|---|---|
| 1 | MISO | 6 | 6 (PB1) |
| 2 | VCC | 2 | 8 |
| 3 | SCK | 4 | 7 (PB2) |
| 4 | MOSI | 8 | 5 (PB0) |
| 5 | RESET | 1 | 1 (PB5) |
| 6 | GND | 7 | 4 |

X4-3 (PB3) und X4-5 (PB4) bleiben frei. Die Aderfarben am ISP-Kabel sind nicht einheitlich – Pin 1 nicht an der roten Ader festmachen, sondern nachmessen.

### Vorbereitung

- Gleis abklemmen. Über das Gleis käme das DCC-Signal über R9 auf SCK.
- PROG-Jumper offen: er liegt auf PB0 = MOSI.
- Motor abstecken.
- Versorgung: AVRISP mkII, Atmel-ICE und JTAGICE mkII liefern keinen Strom. 5 V extern an X4-2 und X4-7 anlegen. Ein Arduino als ISP versorgt die Platine über seinen 5-V-Pin mit.

### Ablauf

1. Einstellungen wie in der Tabelle oben, Programmer passend wählen.
2. **Werkzeuge → Bootloader brennen** – schreibt die Fuses.
3. **Sketch → Hochladen mit Programmer**.

Mit AVRISP mkII unter Windows braucht avrdude den Treiber libusb-win32, installiert mit [Zadig](https://zadig.akeo.ie/) (Options → List All Devices → AVRISP mkII → libusb-win32). Mit dem Treiber von Microchip Studio findet avrdude den Programmer nicht; im Geräte-Manager kann das Gerät nach dem Wechsel weiter unter „Microchip Tools“ stehen, maßgeblich ist der Treiberanbieter im Reiter „Treiber“. Alternativ Fuses und HEX-Datei (Sketch → Kompilierte Binärdatei exportieren) mit Microchip Studio schreiben; dabei die Fuse DWEN nicht setzen.

### Fehlerbilder

| Fehler | Ursache |
|---|---|
| `'class EEPROMClass' has no member named 'update'` | Falsches Board gewählt (EEPROM-Bibliothek eines anderen Kerns). Board ATtiny25/45/85 aus ATTinyCore wählen. |
| avrdude findet den AVRISP mkII nicht | Treiber von Microchip Studio aktiv, siehe oben |
| LED am AVRISP mkII blinkt orange, avrdude: `SCK fail, Target reverse inserted` | Programmer misst 0 V an RESET: Stecker verkehrt, Wackelkontakt am Adapter oder RESET nicht verbunden. Am Prototyp gibt es keinen externen Pull-up an RESET. Beim ersten Aufbau war es ein Kontaktproblem der gesteckten Verbindung; angelötet lief es. |
| LED am AVRISP mkII rot | Keine Zielspannung, 5 V an X4 fehlen |
| `device signature = 0x000000` | Verbindung, PROG-Jumper oder ISP-Takt zu hoch (neuer ATtiny läuft mit 1 MHz, ISP-Takt unter 250 kHz) |
| B.O.D. steht auf „Disabled“ | Einstellung springt beim Boardwechsel zurück, vor „Bootloader brennen“ prüfen |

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
4. Weichenbefehl für den Stepper senden, z. B. DCC-EX `<a 27 0>`
   - `0` (Rot) = normale Richtung, `1` (Grün) = umgekehrte Richtung
   - LED blinkt langsam
5. Weichenbefehl für den LED-Ausgang senden, z. B. DCC-EX `<a 28 0>`
   - `0` (Rot) = normal: danach schaltet `1` die LED ein, `0` aus
   - `1` (Grün) = invertiert: danach schaltet `1` die LED aus, `0` ein
   - Programmierung beendet

Die Richtung des Befehls beim Anlernen wird im EEPROM gespeichert (`Step_Invers`, `LED_Invers`). Geht die LED mit `0` an und mit `1` aus, wurde sie mit `1` angelernt – mit `0` neu anlernen.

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
