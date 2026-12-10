# Firmware v1.0 – Entwicklungsnotizen

Notizen für die Firmware des CTrack-Decoders v1.0 mit ATtiny1614 und TMC2226. Die Firmware gibt es noch nicht. Hier wird gesammelt, was beim Schreiben und Einrichten beachtet werden muss. Hintergründe und Herleitungen stehen in den [Entwicklungsnotizen des CTrack-Decoders](../hardware/SlowThrowDecoder_CTrack/README.md#entwicklungsnotizen-v10).

## Board-Paket und Einstellungen

Board-Paket [megaTinyCore](https://github.com/SpenceKonde/megaTinyCore), Board „ATtiny3224/1624/1614/1604/824/814/804/424/414/404/214/204“.

| Einstellung | Wert | Grund |
|---|---|---|
| Chip | ATtiny1614 | |
| Clock | 20 MHz internal | Laufzeit des DCC-Interrupts, siehe [Timing](#timing-des-dcc-interrupts) |
| millis()/micros() Timer | TCD0 (Standard bei der 1-Serie) | Grundlage der Laufzeitanalyse; TCA0 bleibt frei für STEP und LED |
| attachInterrupt Mode | On all pins (Standard) | NmraDcc nutzt `attachInterrupt()` an PA7 |
| BOD Voltage Level | 4.2V | 20 MHz sind laut Datenblatt nur bei 4,5–5,5 V zulässig |
| BOD Mode | Enabled/Enabled | _offen_, ob „Sampled“ zum Stromsparen reicht |
| Save EEPROM | EEPROM retained | CVs und Adressen bleiben beim Neuprogrammieren erhalten |
| UPDI/Reset Pin Function | UPDI (Standard) | Sonst ist der Chip nur noch mit Hochvolt-UPDI programmierbar |
| Programmer | Atmel-ICE (`atmelice_updi`) oder SerialUPDI | siehe [PoC](../hardware/SlowThrowDecoder_PoC/README.md#updi-programmierung) |

## Fuses

| Fuse | Wert | Bedeutung | Geschrieben bei |
|---|---|---|---|
| OSCCFG (fuse2) | `0x02` | FREQSEL = 20 MHz | jedem Upload über UPDI |
| BODCFG (fuse1) | `0xE5` | LVL = 4,2 V (BODLEVEL7), ACTIVE = an, SLEEP = an, Abtastung 1 kHz | nur „Bootloader brennen“ |
| SYSCFG0 (fuse5) | EESAVE = 1, RSTPINCFG = UPDI | EEPROM bleibt beim Löschen erhalten | „Bootloader brennen“; laut `platform.txt` beim Upload mit avrdude ebenfalls, mit SerialUPDI nicht |

Herkunft der Werte: Fuse-Beschreibung im [Datenblatt](../docs/datasheets/ATtiny1614-16-17_datasheet_DS40002204A.pdf) (Kap. 6.10) und `boards.txt`/`platform.txt` von megaTinyCore (Git `0f883ad`). Der BODCFG-Wert setzt sich aus den Menüeinträgen zusammen (`bodlevbits` 111, `bodmodebits` 00101).

**Reihenfolge bei einem neuen Chip:**

1. Einstellungen wie oben wählen.
2. Einmal „Bootloader brennen“ ausführen. Es gibt keinen Bootloader, der Menüpunkt schreibt nur alle Fuses. Dabei wird der Chip gelöscht, auch das EEPROM, weil EESAVE erst danach gesetzt ist.
3. Sketch hochladen. OSCCFG wird dabei jedes Mal mitgeschrieben.

Ändert sich BOD oder „Save EEPROM“, Schritt 2 wiederholen. Danach ist das Programm weg, das EEPROM bleibt mit EESAVE erhalten.

## Timing des DCC-Interrupts

Ausführlich mit Zahlen: [Laufzeit des DCC-Interrupts](../hardware/SlowThrowDecoder_CTrack/README.md#laufzeit-des-dcc-interrupts). Für die Software heißt das:

- Kein Code darf die Interrupts länger als einige µs sperren. Bei 20 MHz bleiben im ungünstigsten Fall etwa 14 µs Reserve bis zum nächsten DCC-Halbbit.
- Kommt eine Flanke, während der DCC-Interrupt läuft, geht sie verloren (megaTinyCore löscht die Port-Flags am Ende).
- **Kein SoftwareSerial während DCC-Empfang.** Es sperrt die Interrupts für ein ganzes Byte (≈ 87 µs bei 115200 Bd).
- Eigene Interrupt-Routinen (z. B. für STEP-Erzeugung) kurz halten.
- EEPROM-Schreibzugriffe sperren die Interrupts nur kurz, halten aber `loop()` auf, siehe [EEPROM](#eeprom).
- Laufzeit am PoC messen: Testpin-Makros `SET_TP3`/`CLR_TP3` in NmraDcc auf einen freien Pin legen und mit dem Oszilloskop prüfen.
- Idee: `attachInterrupt` Mode „Port A only“ spart den Verteiler für Port B, Auswirkung auf die Laufzeit _offen_.

## EEPROM

Frage: Blockiert das Schreiben ins EEPROM die Interrupts und damit den DCC-Empfang?

**Datenblatt** (Kap. 9.3.2.4, Tab. 36-38):

- Beim EEPROM läuft die CPU während Schreiben und Löschen weiter (Befehle WP, ER, ERWP). Beim Flash und beim Löschen des ganzen EEPROM (EEER) hält die CPU an.
- Ein Erase-Write (ERWP) dauert typisch 4 ms. Geschrieben werden nur die Bytes, die im Page-Buffer geändert wurden.
- Lebensdauer: 100.000 Schreib-/Löschzyklen.

**megaTinyCore** (`EEPROM.h`, Git `0f883ad`):

- `EEPROM.write()` wartet zuerst mit **freigegebenen** Interrupts, bis der vorherige Schreibvorgang fertig ist. Dann sperrt es die Interrupts für wenige Takte, schreibt das Byte in den Page-Buffer und startet ERWP.
- Jedes Byte ist ein eigener ERWP-Vorgang. Ab dem zweiten Byte in Folge wartet `write()` also jeweils etwa 4 ms.
- `EEPROM.update()` und `put()` schreiben nur geänderte Bytes.

**Folgen für die Firmware:**

- Der DCC-Interrupt läuft weiter, der Empfang ist nicht gefährdet.
- `loop()` und damit `Dcc.process()` stehen bei mehreren Bytes in Folge je etwa 4 ms. NmraDcc hält nur ein empfangenes Paket vor, dabei können Pakete verloren gehen. Unkritisch, weil die Zentrale Befehle wiederholt, aber nicht während einer Fahrt des Motors schreiben, wenn die Schritte aus `loop()` erzeugt werden.
- Kein EEPROM-Schreiben in Interrupt-Routinen. Laut Kommentar in megaTinyCore kann sonst die CPU angehalten werden.
- Zustände wie die LED-Stellung nicht bei jedem Umschalten schreiben, sondern nur bei Änderung (`update()`) und wenn möglich verzögert. Bei 100.000 Zyklen reichen sonst z. B. 50 Schaltvorgänge pro Tag knapp 5,5 Jahre.
- Nach dem Einschalten lehnt der NVM-Controller Schreibzugriffe kurz ab. Mit UPDI als Reset-Pin-Funktion ist diese Sperrzeit laut Datenblatt (Kap. 9.3.2.5) abgeschaltet.

## TMC2226 über UART

Details: [Konfiguration per UART](../hardware/SlowThrowDecoder_CTrack/README.md#konfiguration-per-uart).

- Hardware-USART0 auf PB2 (TX) / PB3 (RX), TX über 1 kΩ an PDN_UART.
- Nach dem Einschalten zuerst `GCONF.pdn_disable = 1` und `GCONF.mstep_reg_select = 1` setzen, sonst wirken PDN und die MS-Pins weiter.
- Slave-Adresse 0 (MS1/MS2 auf GND). Am PoC per Jumper einstellbar, siehe [Konfigurations-Jumper](#konfigurations-jumper).

### UART im Betrieb

Die Register des TMC2226 bleiben gesetzt, solange er versorgt ist. Die UART wird nur gebraucht:

- **Beim Start:** komplette Konfiguration schreiben, über IFCNT prüfen.
- **Nach einem Reset des TMC:** Er setzt alle Register zurück, wenn VS unter 3,5–4,6 V fällt (Datenblatt Kap. 17 und Tab. „Detector levels“). Erkennbar am Flag `GSTAT.reset`. Fällt VS so weit, ist vermutlich auch der ATtiny durch den BOD (4,2 V hinter dem 5-V-Regler) im Reset und konfiguriert neu. Darauf nicht verlassen: vor jeder Stellbewegung `GSTAT` lesen und bei `reset` neu konfigurieren.
- **Optional zur Diagnose:** `GSTAT.drv_err`, `DRV_STATUS` (Übertemperatur, Kurzschluss, offene Last), `SG_RESULT` zum Einstellen von StallGuard.

Nicht nötig im Betrieb: Stillstandsstrom (IHOLD, automatisch), Stall-Erkennung (über den DIAG-Pin). Die Leitung ist also fast immer frei.

Die UART-Leitung muss in Ruhe High sein (Datenblatt Kap. 4.1). Wird USART0 per PORTMUX auf andere Pins gelegt, PB2 als Ausgang High setzen oder einen Pull-up vorsehen.

### Konfigurations-Jumper

Am PoC liegen MS1, MS2, SPREAD und STDBY per Steckjumper auf GND oder +5 V, CLK fest auf GND. Details: [PoC-README](../hardware/SlowThrowDecoder_PoC/README.md#konfigurations-jumper-des-tmc2226).

- **Adresse:** MS1/MS2 bestimmen die Slave-Adresse 0–3. Die Firmware nutzt entweder die feste Adresse aus der Konfiguration oder sucht beim Start die Adressen 0–3 ab (Lesezugriff auf IFCNT oder IOIN).
- **Jumper lesen:** Register IOIN (0x06): Bit 2 MS1, Bit 3 MS2, Bit 8 SPREAD_EN. Bits 31..24 VERSION = 0x21 bestätigen den TMC2226. Sinnvoll als Debug-Ausgabe beim Start.
- **Mikroschritte:** `GCONF.mstep_reg_select = 1` setzen, sonst wirken MS1/MS2 weiter als Mikroschritt-Auswahl.
- **SPREAD:** Ein High-Pegel invertiert `GCONF.en_SpreadCycle`. Den gewünschten Modus aus IOIN-Bit 8 und `en_SpreadCycle` zusammen ableiten.
- **STDBY:** Im Standby keine UART, nach dem Verlassen alle Register auf Werkszustand. Danach komplett neu konfigurieren (`GSTAT.reset` prüfen). ENN muss im Standby Low sein – nur möglich, wenn ENN von einem ATtiny-Pin getrieben wird. Vor dem Standby den Motor anhalten.

### Debug-Ausgabe über die TMC-UART

Möglich, nur als Ausgabe: FTDI-RX an die PDN_UART-Leitung, FTDI-TX nicht anschließen. Der Mikrocontroller sendet Text über dieselbe USART wie an den TMC.

- **Sicher gegenüber dem TMC:** Er reagiert nur auf Datagramme mit gültigem Sync-Nibble, eigener Knotenadresse und CRC8 (Kap. 4.2). Die Knotenadresse 0 müsste als Byte `0x00` direkt nach dem Sync-Byte stehen. Reiner ASCII-Text enthält kein `0x00`, kann den TMC also nicht ansprechen. Keine Binärdaten ausgeben.
- Falsche Daten behandelt der TMC als Fehler und wartet danach 12 Bitzeiten Ruhe ab (Kap. 4.1). Vor einem TMC-Zugriff deshalb den Debug-Puffer leeren (`Serial.flush()`) und eine kurze Pause einlegen.
- Baudrate gemeinsam, 9000 Bd bis fCLK/16 (Kap. 4.1), z. B. 115200 Bd.
- Im Eindraht-Betrieb empfängt die USART ihre eigenen Bytes. Vor dem Lesen einer TMC-Antwort den Empfangspuffer leeren.
- Im Terminal erscheinen auch die TMC-Datagramme als Binärzeichen.
- Die Hardware-USART sendet per Interrupt aus einem Puffer und sperrt die Interrupts nicht wie SoftwareSerial. Die Laufzeit des USART-Interrupts kommt aber zur Latenz des DCC-Interrupts dazu (nicht gemessen).

Vorteil gegenüber Soft-Serial auf PA1/PA2: keine zusätzlichen Pins, PA1/PA2 bleiben frei für VS-Messung und Endlagensensor, und es geht auch auf der fertigen Platine über einen Messpunkt an der UART-Leitung. Am PoC über J16, siehe [UART mithören](../hardware/SlowThrowDecoder_PoC/README.md#uart-mithören-j16).
- Jede Schreibung über das Zählregister IFCNT bestätigen.
- Mikroschritte über `CHOPCONF.MRES`, Strom über `IHOLD_IRUN`.

## DIAG an PA5

DIAG des TMC2226 liegt an PA5. Details: [PoC-README](../hardware/SlowThrowDecoder_PoC/README.md#diag-an-pa5).

- PA5 als Eingang mit Interrupt auf die steigende Flanke. Der Stall wird nur als Impuls gemeldet, Pollen kann ihn verpassen.
- Bei einem Interrupt per UART `DRV_STATUS` und `GSTAT` lesen: Stall oder Treiberfehler.
- Treiberfehler bleiben gesetzt, bis ENN (PA4) einmal High war.
- StallGuard nur im StealthChop-Modus: `en_SpreadCycle = 0` und SPREAD-Jumper auf GND (High invertiert, siehe [Konfigurations-Jumper](#konfigurations-jumper)).
- Einstellen: SG_RESULT (0x41) während der Fahrt lesen, SGTHRS (0x40) und TCOOLTHRS (0x14) passend zur Stellgeschwindigkeit setzen.
- Bei sehr langsamer Bewegung wird das StallGuard-Signal schwach. Ob die Endlagenerkennung so funktioniert, ist am PoC zu testen – _offen_.

## STEP oder INDEX an PB0

Am PoC wählt Jumper J15, ob PB0 an STEP oder an INDEX des TMC2226 liegt. Details: [PoC-README](../hardware/SlowThrowDecoder_PoC/README.md#step-oder-index-an-pb0).

**J15 auf 2–3 (Standard):** PB0 erzeugt STEP über TCA0 WO0, wie unter [Pinbelegung](#pinbelegung).

**J15 auf 1–2 (VACTUAL):**

- PB0 als Eingang, nie als Ausgang (R21 begrenzt im Fehlerfall auf ca. 5 mA).
- `GCONF.index_step = 1`: INDEX wechselt bei jedem ausgeführten Schritt.
- Bewegung per UART über VACTUAL (0x22), Richtung über das Vorzeichen. VACTUAL = 0 hält den Motor an, dann reagiert der TMC wieder auf STEP (durch R20 auf Low).
- Schritte in Hardware zählen: PB0 über das Event-System (PORTB → ASYNCCH1 oder SYNCCH1) auf TCA0, `TCA0.EVCTRL` mit CNTEI = 1 und EVACT = ANYEDGE. TCA0 ist frei, weil kein STEP erzeugt wird.
- Rampen gibt es im TMC2226 nicht: Beschleunigen und Bremsen durch schrittweises Ändern von VACTUAL.
- Welche Betriebsart CTrack bekommt, ist _offen_.

## Spannungsmessung VS

Am PoC optional: Teiler R18 100 kΩ / R19 8,2 kΩ an PA1 (AIN1), per Jumper J14 zugeschaltet. Details: [PoC-README](../hardware/SlowThrowDecoder_PoC/README.md#spannungsmessung-vs-an-pa1).

- ADC-Referenz: intern 2,5 V (`VREF.CTRLA`, ADC0REFSEL = 2V5).
- Umrechnung: VS = ADC · 2,5 V / 1023 · 108,2 / 8,2 ≈ ADC · 32,2 mV.
- Digitalen Eingangspuffer abschalten: `PORTA.PIN1CTRL = PORT_ISC_INPUT_DISABLE_gc`.
- PA1 nie als Ausgang schalten, solange J14 gesteckt ist.
- Toleranz von Widerständen (1 %) und Referenz geht direkt ein. Einmal mit dem Multimeter kalibrieren, Korrekturfaktor im EEPROM ablegen.
- Anwendung: vor einer Stellbewegung auf Unterspannung prüfen, Wert über die Debug-Ausgabe melden.

## Pinbelegung

Siehe [Pinbelegung (Vorschlag)](../hardware/SlowThrowDecoder_CTrack/README.md#pinbelegung-vorschlag). Wichtig für die Software:

- PA7 = DCC (`Dcc.pin()` mit `PIN_PA7`)
- PA6 = PROG-Taster, abgefragt, kein Interrupt (asynchroner Pin, störempfindlich)
- PB0 = STEP über TCA0 WO0

## Offene Punkte

- [ ] BOD-Modus festlegen (Enabled oder Sampled)
- [x] Prüfen, ob EEPROM-Schreibzugriffe Interrupts sperren (siehe [EEPROM](#eeprom))
- [ ] CV-Belegung für Adresse, Stellzeit und TMC-Register
- [ ] Laufzeit des DCC-Interrupts am PoC messen
- [ ] Debug-Ausgabe über die TMC-UART am PoC testen (TMC-Konfiguration danach per IFCNT/Register zurücklesen prüfen)
- [ ] Adress-Suche 0–3 und IOIN-Auswertung der Jumper am PoC testen
- [ ] Schwelle für Unterspannung an VS festlegen – _offen_
- [ ] Schrittzählung über INDEX und TCA0-Event am PoC testen
