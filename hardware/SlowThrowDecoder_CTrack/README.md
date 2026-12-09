<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/slowthrow-logo-dark.svg">
  <img src="../../docs/logo/slowthrow-logo.svg" alt="SlowThrow" height="64">
</picture>

# Decoder für C-Gleis Weichen

DCC-Schrittmotor-Decoder für Märklin-C-Gleis-Standardweichen. Ein Decoder pro Weiche, Versorgung direkt aus dem Gleis.

Basiert auf dem ATTiny Mini Stepper (Platine 552) aus dem Projekt [MobaLedLib](https://github.com/Hardi-St/MobaLedLib_Docu/tree/master/Platinen/552_MiniStepper).

## Schaltungsübersicht

| Baugruppe | Umsetzung |
|---|---|
| Versorgung | Brückengleichrichter am Gleis (DCC), Linearregler 5 V |
| DCC-Eingang | Über 22-kΩ-Vorwiderstand direkt auf den ATtiny (ohne Optokoppler) |
| Mikrocontroller | ATtiny (ATtiny85 oder ATtiny1614, siehe Entwicklungsnotizen), interner Oszillator |
| Schrittmotor-Treiber | TMC2226 im HTSSOP-28 (siehe Entwicklungsnotizen) |
| Mikroschritt | per UART vom ATtiny (Register CHOPCONF.MRES), keine Jumper |
| LED-Ausgang | N-MOSFET, für Weichenlaterne oder Status-LED |
| Programmierung | ISP-Stecker, PROG-Jumper zum Anlernen der DCC-Adresse |

## Versionen

| Version | Datum | Änderungen |
|---|---|---|
| v1.0 | _in Entwicklung_ | Erste eigene Version, Weiterentwicklung des Prototyps [WeichenDecoder Rev B v2.1](../archiv/) |

## Entwicklungsnotizen v1.0

Stückliste für einen ersten Testaufbau: [`PoC.md`](PoC.md)

### Platinenform: eine Platine für linke und rechte Weiche

Im Stummiforum wurde ein [PCB-Layout gezeigt, das in die linke und die rechte C-Gleis-Weiche passt](https://www.stummiforum.de/t195683f7-ATTiny-Mini-Stepper-Platine-fuer-MaeTrix-C-Weichen.html#msg2323034). Das ist eine gute Vorlage für v1.0: Eine gemeinsame Platinenform für beide Weichenrichtungen spart eine zweite Variante.

### Mikrocontroller: ATtiny1614 statt ATtiny85 (in Prüfung)

Für v1.0 wird der Wechsel vom ATtiny85 auf den **ATtiny1614** (tinyAVR 1-Serie) geprüft.

#### Gründe

- **Mehr Pins:** 11 I/O statt 5 – Platz für Endlagensensor (z. B. Hall-Sensor am Schlitten), DIAG des Treibers, getrennte PROG- und DIR-Pins und eine Stellungsrückmeldung.
- **Mehr Speicher:** 16 KB Flash / 2 KB RAM statt 8 KB / 512 B. Die bestehende Firmware belegt auf dem ATtiny85 rund 6,4 KB.
- **UPDI statt ISP:** Programmierung über einen Pin, mit USB-Seriell-Adapter und Widerstand (SerialUPDI). Kalibrierter interner Oszillator, keine Takt-Fuses und kein Bootloader mehr – die Falle „Bootloader nach dem Sketch gebrannt“ fällt weg.
- **Preis:** ca. 0,65–0,80 € (DigiKey, RS, Mouser) gegenüber ca. 1,30–1,60 € für den ATtiny85.
- **Zukunft:** Der ATtiny85 wird teils schon als „not recommended for new designs“ (NRND) geführt.

#### Gehäuse

| Chip | Gehäuse | mit Beinchen | Fläche |
|---|---|---|---|
| ATtiny85-20SU | SOIC-8 breit (208 mil) | 5,3 × 8,0 mm | ca. 42 mm² |
| ATtiny1614-SSNR | SOIC-14 schmal (150 mil) | 8,65 × 6,0 mm | ca. 52 mm² |

Rastermaß bei beiden 1,27 mm, gut von Hand lötbar.

#### Verworfene Alternativen

- ATtiny412 / 212 (SOIC-8 schmal): passen von den Pins, aber nur 4 KB bzw. 2 KB Flash – zu wenig für NmraDcc. Der 412 käme nur mit einer eigenen, schlanken DCC-Auswertung in Frage.
- ATtiny45 / 25: pinkompatibel zum ATtiny85, aber 4 KB bzw. 2 KB Flash.
- ATtiny1616 im VQFN-20 (3 × 3 mm): kleiner, aber nicht von Hand lötbar.

#### Pinbelegung (Vorschlag)

Geprüft am Datenblatt [`ATtiny1614-16-17_datasheet_DS40002204A.pdf`](../../docs/datenblaetter/ATtiny1614-16-17_datasheet_DS40002204A.pdf) (Kap. 4.1 Pinout, Tab. 5-1 I/O-Multiplexing).

| Pin (SOIC-14) | Port | Funktion | Hinweis |
|---|---|---|---|
| 1 | VDD | 5 V | 100 nF direkt am Pin |
| 2 | PA4 | ENN zum TMC2226 | externer Pull-up 10 kΩ: Endstufe aus, bis die Firmware den Treiber konfiguriert hat |
| 3 | PA5 | DIAG vom TMC2226 | Eingang, high bei Stall oder Treiberfehler |
| 4 | PA6 | PROG-Taster | gegen GND, interner Pull-up, wird abgefragt (kein Interrupt) |
| 5 | PA7 | DCC-Eingang | über 22 kΩ oder 47 kΩ vom Gleis (auf der PoC-Platine per Jumper wählbar), synchroner Pin |
| 6 | PB3 | UART RX ← PDN_UART | USART0 RxD, Standardposition |
| 7 | PB2 | UART TX → PDN_UART | USART0 TxD, Standardposition, über 1 kΩ |
| 8 | PB1 | DIR | |
| 9 | PB0 | STEP | TCA0 WO0 – erlaubt später Schrittimpulse per Timer-Hardware |
| 10 | PA0 | UPDI | Programmierung und Debugging, nicht als GPIO nutzen |
| 11 | PA1 | PoC: Debug TX (Soft-Serial) – später Messung Gleisspannung | AIN1, Spannungsteiler von VS z. B. 47 kΩ / 10 kΩ |
| 12 | PA2 | PoC: Debug RX (Soft-Serial) – später Endlagensensor | z. B. Hall-Sensor |
| 13 | PA3 | LED-Ausgang | Gate des 2N7002K; TCA0 WO3 – PWM zum Dimmen möglich |
| 14 | GND | GND | |

Damit sind alle 11 I/O belegt.

##### Asynchrone Pins

Laut Datenblatt (Tab. 5-1, Anm. 2, und Kap. 16.3.3.1) haben die Pins Px2 und Px6 – hier PA2, PA6 und PB2 – eine vollständig asynchrone Flankenerkennung: Sie lösen schon bei Impulsen kürzer als ein Systemtakt aus und wecken aus jedem Schlafmodus. Alle anderen Pins brauchen mindestens einen Takt. Für das DCC-Signal bringt das keinen Vorteil (ein halbes 1-Bit dauert 58 µs, rund 1000 Takte), macht den Eingang aber empfindlicher für kurze Störspitzen vom Gleis. DCC liegt deshalb auf dem synchronen PA7, der abgefragte PROG-Taster auf PA6.

##### DCC-Eingang über 22 kΩ

Ohne Optokoppler fließt Strom über die internen Schutzdioden des Pins. Grenzwerte laut Datenblatt (Tab. 36-1):

- Injektionsstrom je Pin: ±1 mA bei 4,9 V < VDD ≤ 5,5 V, ±15 mA bei VDD ≤ 4,9 V; Summe aller Pins ±45 mA.
- Bei 20 V Gleisspannung und 22 kΩ: (20 V − 0,7 V − 5,6 V) / 22 kΩ ≈ 0,6 mA. Bei 24 V ≈ 0,8 mA. Innerhalb der Grenze, aber mit wenig Reserve.
- Mit 47 kΩ halbiert sich der Strom. Eingangspegel: high ab 0,7 × VDD (3,5 V), Leckstrom < 0,05 µA – auch mit 47 kΩ unkritisch. Am PoC beide Werte testen; die Testplatine hat dafür einen Jumper (siehe [`PoC.md`](PoC.md)).

##### UART

- USART0 liegt standardmäßig auf PB2 (TxD) / PB3 (RxD), alternativ auf PA1 / PA2 (PORTMUX, Tab. 5-1).
- Anschluss an den TMC2226 wie in dessen Datenblatt (Abb. 4.1): TxD über 1 kΩ, RxD direkt an PDN_UART.
- Alternative mit einem Pin: One-Wire-Halbduplex mit LBME (USARTn.CTRLA) und Open-Drain ODME (USARTn.CTRLB), Datenblatt Kap. 24.3.1 und 24.3.3.2.6. Dann braucht die Leitung einen externen Pull-up. Würde PB3 freimachen.

##### Debugging

- **Soft-Serial auf PA1/PA2** für Debug-Ausgaben im PoC. Achtung: SoftwareSerial sperrt beim Senden die Interrupts für die Dauer eines Bytes (≈ 87 µs bei 115200 Bd, ≈ 1 ms bei 9600 Bd). Das ist länger als ein DCC-Halbbit; während Debug-Ausgaben gehen DCC-Pakete verloren. Debug-Ausgaben daher nur außerhalb von DCC-Tests oder sparsam einsetzen. Alternativen: UPDI-Debugging oder die Hardware-USART nach der TMC-Konfiguration auf PA1/PA2 umschalten (_offen_).
- **On-Chip-Debugging über UPDI:** Der ATtiny1614 hat laut Datenblatt (Kap. 8.5.8) einen eingebauten Debugger mit zwei Hardware-Haltepunkten sowie Software-Haltepunkten. Mit dem Atmel-ICE nutzbar über Microchip Studio oder MPLAB X; in der Arduino-IDE nicht, das Debug-Protokoll ist laut megaTinyCore nicht offengelegt. Ob sich das ELF aus dem Arduino-Build in Microchip Studio debuggen lässt, ist _offen_.

##### NmraDcc auf dem ATtiny1614

NmraDcc hat keinen eigenen tinyAVR-Zweig (`architectures=*`), nutzt aber nur Arduino-Standardfunktionen. Laut Quellcode (NmraDcc 2.0.x):

- DCC-Interrupt über `attachInterrupt()`; megaTinyCore unterstützt das an jedem Pin, allerdings mit einem gemeinsamen Port-Interrupt, der die Flags abfragt und dann die Funktion aufruft. NmraDcc wechselt die Flankenrichtung per `attachInterrupt()` nur beim Zustandswechsel (Präambel, Startbit). Während der Suche nach dem Startbit reagiert es auf beide Flanken, also auf jedes Halbbit.
- EEPROM über einen eigenen Zweig für `ARDUINO_ARCH_MEGAAVR` (Plattform von megaTinyCore).
- Pegelprüfung im Interrupt per Port-Register oder `digitalRead()`.

###### Laufzeit des DCC-Interrupts

Geprüft durch statische Analyse, nicht auf Hardware. Grundlage: NmraDcc 2.0.17 und megaTinyCore (Stand Git `0f883ad`), kompiliert mit avr-gcc 7.3 für den ATtiny1614 (millis/micros über TCD0, `attachInterrupt` an allen Pins). Ein Testsketch mit Zubehördecoder an PA7 wurde disassembliert. Der längste Pfad wurde in Takten des AVRxt-Kerns (Befehlstabelle im Datenblatt) ausgezählt.

| Abschnitt | Takte (Worst Case) |
| --- | ---: |
| Interrupt-Annahme, Vektor, Sicherung der Register (megaTinyCore) | ≈ 52 |
| Flag-Abfrage über die Port-Pins bis zum Aufruf (PA7 = letztes Bit) | ≈ 67 |
| `ExternalInterruptHandler()` inkl. `micros()`, `attachInterrupt()`, Multiplikation, Paket kopieren | 534 + Wartezeit TCD-Capture |
| Wartezeit auf TCD0-Capture in `micros()` (Synchronisation, 3–10 Abfragen angenommen) | 12–54 |
| Register zurückholen, `reti` | ≈ 48 |
| **Summe** | **≈ 715–755** |

| Takt | Dauer DCC-Interrupt | kürzestes Halbbit (52 µs) | Reserve |
| --- | ---: | ---: | ---: |
| 20 MHz | ≈ 36–38 µs | 1040 Takte | ≈ 14 µs |
| 16 MHz | ≈ 45–47 µs | 832 Takte | ≈ 5 µs |

Bewertung:

- Maßgeblich ist das kürzeste Halbbit, weil NmraDcc bei der Startbit-Suche auf jede Flanke reagiert. Kommt die nächste Flanke, während der Interrupt noch läuft, geht sie verloren: megaTinyCore löscht am Ende die zu Beginn gelesenen Flags.
- Bei **20 MHz** reicht es mit etwa 14 µs Reserve. Davon gehen andere Interrupts ab: der millis-Überlauf von TCD0 mit ≈ 70 Takten (3,5 µs) sowie die USART-Interrupts der TMC-Kommunikation. Bei 16 MHz bleiben nur etwa 5 µs, das ist zu knapp. → **Mit 20 MHz betreiben** (interner Oszillator, bei 5 V zulässig).
- Die Analyse nimmt über alle Verzweigungen den längsten Weg, auch wenn dieser im Programm nie vorkommt. Der echte Worst Case ist also eher kürzer.
- Die Wartezeit auf die TCD-Synchronisation nennt das Datenblatt nicht als Zahl; die 3–10 Abfragen sind eine Annahme.
- Abschnitte mit gesperrten Interrupts im eigenen Code (z. B. SoftwareSerial, siehe Debugging) kommen zur Latenz hinzu und müssen deutlich unter ≈ 10 µs bleiben.
- Die Zeitmessung über `micros()` hat bei 20 MHz eine Auflösung von 1,6 µs. Die Latenz bis zum Zeitstempel schwankt um wenige µs. Gegenüber den Grenzen in NmraDcc (Halbbit 35–82 µs, Vollbit „1“ 82–146 µs) ist das unkritisch.

Ergebnis: Auf dem Papier funktioniert es bei 20 MHz. Ein Nachweis ist das nicht. Am PoC prüfen: Laufzeit über einen Testpin (`SET_TP3`/`CLR_TP3` in NmraDcc) mit dem Oszilloskop messen und Paketverluste zählen.

#### Offene Punkte

- [x] NmraDcc-Unterstützung für den ATtiny1614 im Quellcode prüfen (siehe oben)
- [x] Laufzeit des DCC-Interrupts statisch abschätzen (siehe oben)
- [ ] NmraDcc auf dem ATtiny1614 am PoC testen, Interrupt-Laufzeit mit dem Oszilloskop messen
- [ ] Pinbelegung am PoC prüfen (Vorschlag siehe oben)
- [x] Verträglichkeit des DCC-Eingangs über 22 kΩ im Datenblatt prüfen (innerhalb ±1 mA, siehe oben)
- [ ] DCC-Eingang am PoC mit 22 kΩ und 47 kΩ testen
- [ ] Firmware von Hardis ATTiny_Mini_Stepper auf megaTinyCore portieren
- [ ] Bezugsquelle festlegen – Reichelt führt den ATtiny1614 nicht (DigiKey, Mouser, RS, LCSC)
- [ ] UPDI-Anschluss auf der Platine vorsehen (GND, VCC, UPDI)
- [ ] Endlagenerkennung: Im Forum wird berichtet, dass der Motor nach dem mechanischen Anschlag weiterläuft und manchmal hängen bleibt. Optionen: Hall-Sensor am Schlitten, DIAG-Ausgang des Treibers oder StallGuard beim TMC2226
- [ ] PROG so platzieren, dass er nicht versehentlich ausgelöst wird (beim Prototyp reicht eine Berührung mit dem Finger), und in der Firmware nur einen eindeutigen Tastendruck auswerten

Hintergrund zu diesen Punkten: [Auswertung der Stummiforum-Threads](../../docs/stummiforum-threads.md)

### Schrittmotor-Treiber: TMC2226 statt Steckmodul

Für v1.0 sitzt der Treiber fest auf der Platine statt als Steckmodul. Verglichen wurden zwei ICs im HTSSOP-28-Gehäuse, entschieden ist der **TMC2226**, angebunden per UART an den ATtiny.

Datenblätter: [`TMC2226_datasheet_rev1.10.pdf`](../../docs/datenblaetter/TMC2226_datasheet_rev1.10.pdf), [`DRV8434A_datasheet_SLOSE48_2020-12.pdf`](../../docs/datenblaetter/DRV8434A_datasheet_SLOSE48_2020-12.pdf)

#### Vergleich

| | TMC2226 | DRV8434A |
|---|---|---|
| Hersteller | ADI Trinamic | Texas Instruments |
| Bestellbezeichnung (HTSSOP-28) | TMC2226-SA | DRV8434APWPR |
| Versorgungsspannung | 5,5–29 V (abs. max. 32 V) | 4,5–48 V (abs. max. 50 V) |
| Strom | 1,6 A RMS, 2,8 A Spitze | 1,8 A RMS, 2,5 A Vollausschlag |
| R_DS(on) High- + Low-Side | 0,34 Ω typ. | 0,33 Ω typ. |
| Strommessung | externe Sense-Widerstände (oder intern über R_DS(on)) | intern über R_DS(on), I_FS = VREF / 1,32 V/A, VREF max. 3,3 V |
| Stromgenauigkeit | ±5 % (interne Referenz), ±2 % (VREF 2 V), zzgl. Toleranz R_sense; unabhängig vom Strom, da R_sense zum Motor passt | ±4 % (1–2,5 A), ±6 % (0,5–1 A), ±12 % (0,25–0,5 A), darunter keine Angabe |
| Chopper | StealthChop2 (geräuschlos) oder SpreadCycle | Smart Tune Ripple Control (nur Slow Decay) |
| Mikroschritt per Pin | 1/8, 1/16, 1/32, 1/64 (intern auf 1/256 interpoliert) | Vollschritt bis 1/256 (M0 dreistufig, M1 vierstufig) |
| Konfiguration | Pins oder Eindraht-UART | nur Pins |
| Stall-Erkennung | StallGuard4, nur mit UART, Ausgang DIAG | über Pins: Lernmodus oder Schwelle als Spannung an TRQ_CNT/STL_TH, Ausgang STL_REP (Open Drain) |
| Interner Regler | 5VOUT, max. 25 mA | DVDD, max. 2 mA |
| Logikpegel | VCC_IO 3,0–5,25 V | 1,8 / 3,3 / 5 V, Eingänge max. 5,5 V |
| Sleep/Standby | typ. 160 µA | typ. 2 µA |
| Gehäuse | HTSSOP-28 mit Exposed Pad | HTSSOP-28 mit PowerPAD (alternativ VQFN-24) |

#### Gründe für den TMC2226

- **Kleiner Motorstrom:** Der Mini-Linear-Stepper läuft am A4988-Modul mit Vref 0,22 V, je nach Sense-Widerstand des Moduls (0,1 bzw. 0,068 Ω) also mit ca. 0,28–0,4 A. Der Nennstrom des Motors ist _offen_. Beim TMC2226 lassen sich die Sense-Widerstände passend zum Motor wählen, die Stromregelung arbeitet dann im empfohlenen VREF-Bereich von 2–2,4 V. Beim DRV8434A ist die Genauigkeit für 0,25–0,5 A nur mit ±12 % angegeben, darunter gar nicht – die kleinen Mikroschritt-Stufen liegen bei diesem Motor aber genau dort.
- **Geräusch:** Der Antrieb sitzt direkt in der Weiche, die als Resonanzkörper wirkt. StealthChop ist laut Datenblatt bei kleinen Geschwindigkeiten geräuschlos. Für Smart Tune nennt das DRV8434A-Datenblatt nur „reduces audible noise“.
- **Endlagenerkennung:** StallGuard4 mit DIAG-Ausgang ist eine der Optionen aus den offenen Punkten zum Mikrocontroller.
- **Pins:** Für UART genügt eine Leitung (PDN_UART). Bibliotheken wie TMCStepper sind für 16 KB Flash zu groß; die wenigen benötigten Register (GCONF, IHOLD_IRUN, CHOPCONF, SGTHRS, TCOOLTHRS) werden direkt beschrieben.

#### Gründe für den DRV8434A

- **Spannungsreserve:** 48 V Betrieb, 50 V absolut, gegenüber 29 V bzw. 32 V beim TMC2226. Bei 18–22 V gleichgerichteter Gleisspannung und Spitzen am Gleis ist das deutlich robuster.
- **Stall-Erkennung ohne UART:** Schwelle per Lernmodus oder als Spannung, Meldung über den Open-Drain-Ausgang STL_REP. Laut Datenblatt kann ein hoher Wicklungswiderstand allerdings zu kleinen Torque-Count-Werten führen (Abhilfe: ENABLE auf Hi-Z skaliert ×8); bei sehr hohen oder niedrigen Drehzahlen kann das Lernen fehlschlagen. Der Wicklungswiderstand des Mini-Steppers ist _offen_.
- **Einfache Konfiguration:** Alles über Pins, Mikroschritt bis 1/256 direkt einstellbar.
- **Sleep:** 2 µA statt 160 µA.

#### Wichtigste Daten TMC2226

Aus dem Datenblatt Rev. 1.10 (2023-02-16):

| Parameter | Wert |
|---|---|
| Gehäuse | HTSSOP-28, 9,7 × 6,4 mm über Pins, Raster 0,65 mm, Höhe max. 1,2 mm |
| Exposed Pad | ca. 6,2 × 2,75 mm, ist GND |
| Versorgung VS (Betrieb, interner 5-V-Regler) | 5,5–29 V |
| VS absolut max. | 32 V mit induktiver Last, 33 V Brückenspannung |
| I/O-Spannung VCC_IO | 3,0–5,25 V |
| Interner Regler 5VOUT | max. 25 mA einschließlich Eigenbedarf (typ. 4,5 mA), max. 0,5 W Verlustleistung |
| Motorstrom | 1,6 A RMS dauernd, 2,8 A Spitze |
| Stromaufnahme Standby | typ. 160 µA (STDBY high) |
| Mikroschritt per Pin | MS2/MS1: 00 = 1/8, 01 = 1/32, 10 = 1/64, 11 = 1/16; intern auf 1/256 interpoliert |
| Mikroschritt per UART | Vollschritt bis 1/256 |
| UART | Eindraht über PDN_UART, Baudrate automatisch, Adresse 0–3 über MS1/MS2 |
| Übertemperatur | Abschaltung 143–157 °C, Vorwarnung 120 bzw. 143 °C (per UART einstellbar) |
| Schutz | Kurzschluss, offene Last, Übertemperatur, Unterspannung |

#### Beschaltung laut Datenblatt

| Pin | Beschaltung |
|---|---|
| VS (3, 26) | Elko ≥ 47 µF und Keramik-Kondensator nah am IC |
| CPO–CPI (7, 8) | 22 nF / 50 V |
| VCP (9) | 100 nF nach VS |
| 5VOUT (11) | 2,2–4,7 µF Keramik, kurzer Weg zum Exposed Pad |
| BRA, BRB (27, 2) | je ein Sense-Widerstand nach GND, getrennte GND-Anbindung, low-inductance |
| VREF (21) | Spannungsteiler von 5VOUT, PWM mit RC-Tiefpass oder offen (dann 73 %) |
| CLK (17) | auf GND für internen Takt |
| PDN_UART (18) | UART: TXD über 1 kΩ, RXD direkt; ohne UART: low = Stromabsenkung im Stillstand |
| ENN (5) | high = Endstufe aus |
| SPREAD (10) | low bzw. offen = StealthChop |
| STDBY (24) | high = Standby, interner Pull-down |
| Pin 13 | unbenutzt, darf auf GND |
| Exposed Pad | auf GND-Fläche, möglichst viele Vias |

#### Motorstrom einstellen

Standalone (ohne UART, IRUN = 31): I_RMS = 0,325 V / (R_sense + 0,02 Ω) / √2 × V_VREF / 2,5 V

| R_sense | I_RMS bei VREF ≥ 2,5 V |
|---|---|
| 1,0 Ω | 0,23 A |
| 0,82 Ω | 0,27 A |
| 0,75 Ω | 0,30 A |
| 0,68 Ω | 0,33 A |
| 0,47 Ω | 0,47 A |

- Laut Datenblatt R_sense so wählen, dass der gewünschte Strom bei VREF 2–2,4 V erreicht wird. Unter ca. 0,5–1 V leidet die Genauigkeit.
- Mit UART lässt sich der Strom über IRUN/IHOLD in 1/32-Schritten herunterskalieren. Für volle Mikroschritt-Auflösung IRUN im Bereich 16–31 halten.
- Nach dem Einschalten fließt kurz der volle Strom (IRUN = 31), bis eine andere Einstellung per UART kommt. R_sense deshalb nicht zu klein wählen.
- Interne Sense-Widerstände (OTP-Option) sind erst ab 200 mA RMS spezifiziert und etwas ungenauer. Bei 0,3 A daher externe Widerstände verwenden.

#### StallGuard4

- Funktioniert nur im StealthChop-Modus; DIAG pulst, wenn SG_RESULT unter 2 × SGTHRS fällt. Zusätzlich muss TCOOLTHRS passend zur Geschwindigkeit gesetzt sein.
- SG_RESULT wird einmal pro Vollschritt aktualisiert.
- Bei sehr kleinen Geschwindigkeiten (laut Datenblatt für viele Motoren deutlich unter einer Umdrehung pro Sekunde) ist die Messung instabil. Bei 1280 Vollschritten in 3 s sind es ca. 430 Vollschritte/s; die Schrittzahl pro Umdrehung des Motors ist _offen_.
- Die Schwelle muss am realen Antrieb eingestellt werden: Motor mit normaler Geschwindigkeit fahren, SG_RESULT beobachten, Last bis zum Blockieren erhöhen, mit der Hälfte des kleinsten Werts als SGTHRS starten.

#### Konfiguration per UART

Der TMC2226 wird vollständig vom ATtiny per UART konfiguriert. Jumper für Mikroschritt und das Poti für Vref entfallen.

- MS1/MS2 fest auf GND: UART-Adresse 0. Die Pins wählen dann keinen Mikroschritt mehr, sobald `GCONF.mstep_reg_select = 1` gesetzt ist.
- `GCONF.pdn_disable = 1` setzen, damit PDN_UART nur noch als UART arbeitet.
- Bis die Konfiguration geschrieben ist, läuft der Treiber mit den Pin-Einstellungen und vollem Strom (IRUN = 31). ENN deshalb per Pull-up high halten und erst nach erfolgreicher Konfiguration freigeben.
- Die Register lassen sich zurücklesen, damit kann die Firmware prüfen, ob der Treiber antwortet und die Werte übernommen hat.

#### Parametrierung über CVs (Idee)

Die Treiber-Einstellungen könnten zusammen mit den übrigen Decoder-Einstellungen als CVs im EEPROM des ATtiny liegen und beim Start per UART zum TMC2226 übertragen werden. Kandidaten:

| Einstellung | Register TMC2226 |
|---|---|
| Motorstrom Fahrt / Stillstand | IHOLD_IRUN |
| Mikroschritt | CHOPCONF.MRES |
| Chopper (StealthChop / SpreadCycle) | GCONF.en_SpreadCycle |
| StallGuard-Schwelle und Geschwindigkeitsgrenze | SGTHRS, TCOOLTHRS |
| Stellzeit, Hub (Schritte) | keins – nur Firmware |

CV-Nummern und Wertebereiche sind _offen_.

Zu klären:

- **Programmiergleis:** Die Zentrale erwartet als Bestätigung einen Stromimpuls (ACK). NmraDcc ruft dafür `notifyCVAck()` auf; der Impuls könnte erzeugt werden, indem der Motor kurz bestromt wird. Ob das zuverlässig reicht, ist _offen_.
- **Programmieren auf dem Hauptgleis (POM)** – Stand 12/2026, aus Doku und Quellcode, nicht getestet:
  - **DCC-EX, Release (`master`) und offizielle Doku:** POM nur für Lokdecoder (`<w CAB CV WERT>`, `<b CAB CV BIT WERT>`).
  - **DCC-EX, Entwicklungszweig (`devel`) ab 5.9.3:** zusätzlich `<w A ADRESSE CV WERT>` (Basic Accessory) und `<w E ADRESSE CV WERT>` (Extended Accessory), lineare Adresse 1–2044, nur Byte schreiben, kein Lesen. Der Zweig unterstützt seit 5.9.0 keine AVR-Boards (Arduino Mega) mehr.
  - **NmraDcc:** wertet Zubehör-POM aus (Byte und Bit schreiben, kein Lesen), aber nur mit Decoder-Adressierung (`1AAA0000`) oder im Extended-Format. Das von `<w A …>` gesendete Format mit Ausgangsadresse (`1AAA1AA0`) wird laut Quellcode verworfen; `<w E …>` passt.
  - **JMRI:** erzeugt die Zubehör-POM-Pakete selbst und schickt sie über `<M …>` (Rohpaket) an DCC-EX – funktioniert damit auch mit dem DCC-EX-Release. Mit Adressierungsart „decoder“ entsteht das Format, das NmraDcc annimmt.
  - **Ausweichlösung:** NmraDcc nimmt mit `initAccessoryDecoder(…, OpsModeAddressBaseCV)` Lok-POM-Befehle an eine Ersatz-Lokadresse an, die in zwei CVs steht (z. B. CV 33/34). Diese Adresse darf keiner echten Lok gehören.
- Das bisherige Anlernen der Adresse per PROG-Jumper kann zusätzlich erhalten bleiben.

#### Löten

Das Exposed Pad muss mit GND verlötet sein. Mit dem Lötkolben geht das nur über eine große Durchkontaktierung unter dem Pad, durch die von der Rückseite Lot eingebracht wird. Sonst Heißluft oder Reflow-Platte.

#### Offene Punkte

- [ ] Nennstrom und Schritte pro Umdrehung des Motors ermitteln, danach R_sense festlegen
- [ ] Überspannungsschutz am Gleiseingang: TVS-Diode so wählen, dass die Klemmspannung unter 32 V bleibt, dazu ausreichend Kapazität hinter dem Gleichrichter
- [x] Standalone-Betrieb oder UART: UART
- [ ] CV-Belegung für Decoder- und Treiber-Einstellungen festlegen
- [ ] ACK auf dem Programmiergleis testen
- [ ] Zubehör-POM mit JMRI über DCC-EX testen, als Ausweichlösung Ersatz-Lokadresse (NmraDcc `OpsModeAddressBaseCV`)
- [ ] StallGuard mit dem Mini-Linear-Stepper testen
- [ ] Footprint mit Durchkontaktierung unter dem Exposed Pad für Handlötung vorsehen
- [ ] Preis und Verfügbarkeit prüfen

## Inbetriebnahme

1. Ohne Mikrocontroller: 15–18 V Gleichspannung an den Gleiseingang, V+ und 5 V prüfen
2. ATtiny programmieren (Fuses + Firmware, siehe [`firmware/`](../../firmware/))
3. Motorstrom prüfen (Sense-Widerstände, VREF bzw. IRUN per UART, _offen_)
4. Ausschalten, Motor anschließen
5. Ans Gleis anschließen und DCC-Adresse anlernen (siehe Firmware-README)

## Fertigung

Gerber-Dateien: [`SlowThrowDecoder_CTrack_Gerber/`](SlowThrowDecoder_CTrack_Gerber/)

| Parameter | Wert |
|---|---|
| Platinengröße | _offen_ |
| Lagen | _offen_ |
| Dicke | _offen_ |

## Lizenz

[GNU LGPL 2.1](../../LICENSE) – abgeleitet vom ATTiny Mini Stepper (Platine 552) aus der [MobaLedLib](https://github.com/Hardi-St/MobaLedLib_Docu), © 2021 Dominik und Hardi Stengelin.

