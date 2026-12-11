<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/slowthrow-logo-dark.svg">
  <img src="../../docs/logo/slowthrow-logo.svg" alt="SlowThrow" height="64">
</picture>

# PoC - ATtiny1614 mit TMC2226

Testplatine (Proof of Concept) für den CTrack-Decoder v1.0 mit ATtiny1614 und TMC2226. Erster Testaufbau, noch ohne Rücksicht auf die Platinenform für die Weiche. Hintergrund in den [Entwicklungsnotizen](../SlowThrowDecoder_CTrack/README.md#entwicklungsnotizen-v10).

Stückliste: [`bom.md`](bom.md)

Schaltplan als PDF: [`SlowThrowDecoder_PoC_v1.0_schematics.pdf`](SlowThrowDecoder_PoC_v1.0_schematics.pdf)

Produktionsdaten v1.0 (Gerber X2, Excellon-Bohrdaten, Gerber-Jobdatei): [`SlowThrowDecoder_PoC_Gerber/`](SlowThrowDecoder_PoC_Gerber/), gepackt als [`SlowThrowDecoder_PoC_v1.0.zip`](SlowThrowDecoder_PoC_Gerber/SlowThrowDecoder_PoC_v1.0.zip), erzeugt mit [`tools/kicad_export/gerber.sh`](../../tools/kicad_export/)

## Ziele

- ATtiny1614 per UPDI programmieren, NmraDcc unter megaTinyCore lauffähig
- TMC2226 per UART konfigurieren und Register zurücklesen
- Mini-Linear-Stepper mit StealthChop fahren, Motorstrom über R_sense und IRUN prüfen
- StallGuard4 am Anschlag testen
- Versorgung aus dem Gleis mit Überspannungsschutz

## Stand

| Version | Inhalt |
|---|---|
| v1.0 | Schaltplan und Platine; ERC, DRC und Abgleich Schaltplan–Platine ohne Fehler; Layout reviewt, Platine bestellt |

## Projekt

- KiCad 10, angelegt aus der Vorlage `RCA_Projektvorlage` (Rca.KiCadTemplates), Zeichnungsrahmen im Projekt eingebettet.
- Symbole ATtiny1614 (`rca_Controller:ATtiny1614-SS`) und TMC2226 (`rca_Power:TMC2226-SA`) aus [Rca.KiCadLibs](https://github.com/100prznt/Rca.KiCadLibs), eingebunden über `${RCA_LIB}`.
- Footprint der Motor-Lötpads (`rca_Connectors_Board:SolderPads_1x04_P2.54mm_SMD`) aus Rca.KiCadLibs, Logos aus `rca_Logos` und `../libs/SlowThrow_Logo`.
- Alle übrigen Symbole und Footprints aus den KiCad-Standardbibliotheken.

## Schaltungsblöcke

| Block | Bauteile | Hinweis |
|---|---|---|
| Versorgung | J1 (Schraubklemme RM 5,08), D1 DF10S, D2 SMBJ18A, C1–C3, U1 NCP1117-5.0, R18/R19/C11/J14 VS-Messung | VS ungeregelt hinter dem Gleichrichter, +5V für ATtiny und VCC_IO; Kontroll-LEDs an VS und +5V, siehe [Kontroll-LEDs](#kontroll-leds-der-versorgung); VS-Messung per Jumper an PA1, siehe [Spannungsmessung](#spannungsmessung-vs-an-pa1) |
| DCC-Eingang | R1 22 kΩ, R2 47 kΩ, JP1 | Jumper wählt den Vorwiderstand zu PA7 |
| Mikrocontroller | U2 ATtiny1614, C4 | Pinbelegung siehe [CTrack-README](../SlowThrowDecoder_CTrack/README.md) |
| TMC2226 | U3, C5–C10, R5 UART, R6 ENN, R13/R14 VREF (R14 per Jumper trennbar), J15/R20/R21 STEP/INDEX | CLK fest auf GND (interner Takt); MS1, MS2, SPREAD, STDBY per Steckjumper auf GND oder +5 V, siehe [Konfigurations-Jumper](#konfigurations-jumper-des-tmc2226) |
| Sense-Widerstände | R7–R9 (Spule A), R10–R12 (Spule B), JP2, JP3 | per Jumper wählbar, siehe [Sense-Widerstände](#sense-widerstände) |
| LED, Taster | Q1 2N7002K, R3, J13, D3/R15 Onboard-LED, SW1 | Externe LED (mit eigenem Vorwiderstand) oder Onboard-LED per Jumper, siehe [LED-Ausgang](#led-ausgang-mit-onboard-led) |
| Anschlüsse | J3 UPDI, J4 EXT (PA1/PA2), J16 UART (Mithören und Debug-Ausgabe), J6 Motor (Stiftleiste), J7 Motor (SMD-Lötpads) | J6 und J7 parallel, direkt nebeneinander (A1, A2, B1, B2) |

## Platine

| Merkmal | Wert |
|---|---|
| Größe | 95 × 65 mm, 2 Lagen; Eckradius 5 mm, Mittelpunkt in der Befestigungsbohrung |
| Befestigung | 4 × M3, 5 mm vom Rand; Bohrung 3,2 mm durchkontaktiert, Restring 7 mm mit 8 Vias (0,8/0,4 mm), an GND |
| Bestückung | alle SMD-Bauteile oben (Hotplate), THT: Schraubklemme, Stiftleisten, Taster, Elko |
| Leiterbahnen | 0,25 mm; Netzklasse Power (VS, +5V, Gleis) und Motor (Motor, Sense) 0,35 mm |
| Vias | 0,6/0,3 mm |
| Abstand | 0,2 mm für alle Netze |
| GND | Fläche auf beiden Lagen, Anbindung von Pads und Vias nur über Thermal-Stege (keine eigenen GND-Leiterbahnen). Je zwei Vias am GND-Pad der 2-poligen SMD-Bauteile, Stitching-Vias im Raster 5 mm (Grundraster 2,5 mm, passend zu Umriss und Befestigungsbohrungen), äußere Reihe 2,5 mm vom Rand. GND-Pins 6, 13, 17, 22 des TMC2226 mit kurzer Brücke zum Exposed Pad, Exposed Pad mit Thermal-Vias zur Unterseite |
| Bestückungsdruck | oben Referenzen und Anschlussbelegung; unten SlowThrow- und RCA-Logo, Version, Tabellen (mit Linien) der Jumper JP1, J8–J15 und JP2/JP3 |

Platzierung per Skript, Routing mit dem Autorouter Freerouting (Neuaufbau nach den Schaltplanänderungen, 2026-12-10), Masseführung nach TI SCAA082 „High-Speed Layout Guidelines“. Routing anschließend im Review von Hand nachbearbeitet (Pads rechtwinklig angefahren, Abstände vergrößert).

Schaltplan-PDF erzeugt [`tools/kicad_export`](../../tools/kicad_export/), die 3D-Ansichten stammen aus KiCad.

| Oberseite | Unterseite |
|---|---|
| ![Oberseite](SlowThrowDecoder_PoC_rendering_top.png) | ![Unterseite](SlowThrowDecoder_PoC_rendering_bottom.png) |

## Hinweise

### Exposed Pad des TMC2226

Das Exposed Pad ist laut Datenblatt nicht nur Kühlfläche, sondern GND für Endstufe und Analogteil. Auf der Testplatine:

- Pad mit mehreren Vias auf eine GND-Fläche auf der Unterseite anbinden (Footprint mit Thermal-Vias).
- Gelötet wird auf der Hotplate, deshalb keine Lötbohrung unter dem Pad.
- Sense-Widerstände nah an BRA/BRB, jeder mit eigener GND-Anbindung (siehe Layout-Hinweise im Datenblatt, Kapitel 21).

### Sense-Widerstände

Je Spule ist ein 1,0-Ω-Widerstand fest bestückt. Per Jumper (Stiftleiste 2 × 2) lassen sich 3,3 Ω und 2,2 Ω parallel schalten, ohne umzulöten:

| JP2 / JP3 | R_sense | I_RMS max. (IRUN = 31, VSENSE = 0) |
|---|---|---|
| offen | 1,0 Ω | 0,23 A |
| 1–2 | 1,0 ∥ 3,3 Ω = 0,77 Ω | 0,29 A |
| 3–4 | 1,0 ∥ 2,2 Ω = 0,69 Ω | 0,32 A |
| 1–2 und 3–4 | 1,0 ∥ 3,3 ∥ 2,2 Ω = 0,57 Ω | 0,39 A |

Berechnung: I_RMS = 0,325 V / (R_sense + 0,02 Ω) / √2. Beide Spulen gleich stecken.

- Der feste 1,0-Ω-Widerstand verhindert, dass BRA/BRB ohne Jumper offen bleiben.
- Der Übergangswiderstand eines Jumpers (einige 10 mΩ) liegt nur im Zweig mit 2,2 bzw. 3,3 Ω und verfälscht R_sense um ca. 1 %.
- Feinabstimmung des Stroms danach per IRUN/IHOLD über UART.
- Verlustleistung: Bei 0,39 A RMS trägt der 1,0-Ω-Widerstand ca. 57 % des Stroms, also ca. 0,05 W, im Stillstand ohne Stromabsenkung ca. 0,1 W. 1206 mit 0,25 W hat ausreichend Reserve.
- Layout: Widerstände und Jumper nah an BRA/BRB, kurze GND-Rückführung zum Exposed Pad.

### TVS-Diode

- Die TVS-Diode sitzt hinter dem Gleichrichter parallel zu VS.
- Ihre Sperrspannung (V_RWM) muss über der gleichgerichteten Gleisspannung liegen, die Klemmspannung unter 32 V (Grenzwert TMC2226 mit induktiver Last).
- Für die SMBJ18A gelten nach Datenblatt des Herstellers ca. V_RWM 18 V und Klemmspannung ca. 29 V beim maximalen Impulsstrom – **Werte vor der Bestellung prüfen**.
- Liegt die Gleisspannung der eigenen Zentrale höher, passt die SMBJ18A nicht. Die Gleisspannung der DCC-EX-Zentrale ist _offen_ und vorher zu messen.

### UPDI-Programmierung

Der ATtiny1614 wird über UPDI programmiert (ein Pin plus GND und VCC). Vorhanden:

- **Atmel-ICE:** unterstützt UPDI, in megaTinyCore bzw. avrdude als `atmelice_updi`. Anschluss über den AVR-Port; Belegung laut Atmel-ICE-Handbuch prüfen (nach meinem Stand Pin 2 GND, Pin 3 UPDI, Pin 4 VTG).
- **AVRISP und STK500:** können kein UPDI, für den ATtiny1614 nicht nutzbar.
- **Segger J-Link:** unterstützt keine AVR-Controller.
- **FTDI-Adapter:** als Ausweichlösung mit SerialUPDI (TX über Schottky-Diode oder 4,7 kΩ mit RX verbinden, RX an UPDI). Latency-Timer des Treibers von 16 auf 1 ms stellen, sonst ist es langsam. Ohne UPDI-Aufgabe als Debug-Empfänger nutzbar (siehe unten).

Auf der Testplatine einen dreipoligen UPDI-Anschluss vorsehen (GND, VCC, UPDI).

### Debug-Ausgabe über die TMC-UART

Kein eigener Debug-Anschluss mit Soft-Serial: SoftwareSerial sperrt beim Senden die Interrupts länger als ein DCC-Halbbit. Stattdessen gibt der ATtiny Text über die Hardware-USART aus, die auch den TMC2226 anspricht. Der FTDI-Adapter hört nur mit.

- Anschluss über J16, siehe [UART mithören](#uart-mithören-j16): FTDI-RX an Pin 2 (PDN_UART) oder Pin 1 (UART_TX), GND an Pin 3.
- Nur FTDI-RX anschließen, FTDI-TX bleibt frei. Sonst treiben FTDI und ATtiny gegeneinander.
- FTDI-Adapter mit 5-V-Pegel verwenden oder prüfen, ob der RX-Eingang 5 V verträgt.
- Baudrate gemeinsam mit dem TMC, z. B. 115200 Bd. Nur Text ausgeben, keine Binärdaten.
- Hintergrund und Regeln für die Software: [Firmware-Notizen](../../firmware/development-notes.md#debug-ausgabe-über-die-tmc-uart).

PA1 und PA2 sind damit frei. Auf der Testplatine auf eine Stiftleiste führen (GND, 5 V, PA1, PA2), für spätere Versuche mit Spannungsmessung und Endlagensensor. Die Spannungsmessung an PA1 ist per Jumper vorgesehen, siehe [Spannungsmessung](#spannungsmessung-vs-an-pa1).

### UART mithören (J16)

J16 führt beide Seiten des UART-Serienwiderstands R5 (1 kΩ) heraus. Damit lässt sich die Kommunikation zwischen ATtiny und TMC2226 mit einem Logikanalysator mithören und nach Richtung trennen:

| Pin | Signal | Inhalt |
|---|---|---|
| 1 | UART_TX (Seite ATtiny, vor R5) | nur ATtiny → TMC |
| 2 | PDN_UART (Seite TMC, hinter R5) | beide Richtungen |
| 3 | GND | Bezug |

- Während der TMC antwortet, hält der TX des ATtiny Pin 1 auf High. Die Antwort erscheint nur an Pin 2.
- Zwei Kanäle an Pin 1 und 2, UART-Decoder mit 8N1 und der eingestellten Baudrate.
- Nur hochohmig anschließen: Logikanalysator oder RX eines USB-UART-Adapters. Nie einen TX-Ausgang anschließen.
- Pegel 5 V. Bei Logikanalysator und USB-UART-Adapter prüfen, ob die Eingänge 5 V vertragen.
- J16 ersetzt den früheren zweipoligen DEBUG-Anschluss J5.

### Takt und Brown-out-Erkennung (Fuses)

Keine Bauteile, aber beim ersten Programmieren einzustellen:

| Einstellung | Wert | Hinweis |
|---|---|---|
| Takt | 20 MHz intern | Fuse OSCCFG, wird bei jedem Upload mitgeschrieben |
| BOD | **4,2 V**, Enabled/Enabled | Fuse BODCFG = `0xE5`; 20 MHz sind nur bei 4,5–5,5 V zulässig |
| Save EEPROM | EEPROM retained | Fuse SYSCFG0 |

BOD und EEPROM-Einstellung schreibt megaTinyCore nur bei „Bootloader brennen“. Deshalb einmal vor dem ersten Upload ausführen. Details in den [Firmware-Notizen](../../firmware/development-notes.md#fuses).

### DCC-Eingang mit wählbarem Widerstand

Auf der Testplatine sind beide Eingangswiderstände vorgesehen und per Jumper wählbar:

```
Gleis ──┬── 22 kΩ ── Pin 1 ┐
        │                  ├─ Pin 2 ── PA7 (DCC)
        └── 47 kΩ ── Pin 3 ┘
```

- Jumper 1–2: 22 kΩ (wie Hardis Original), ca. 0,6 mA in die Schutzdiode bei 20 V Gleisspannung
- Jumper 2–3: 47 kΩ, ca. 0,3 mA – mehr Reserve zur Grenze von ±1 mA (ATtiny1614-Datenblatt, Tab. 36-1)
- Kein Jumper: DCC-Eingang getrennt

### Konfigurations-Jumper des TMC2226

CLK liegt fest auf GND, der TMC2226 läuft mit dem internen Takt (ca. 12 MHz). Der ATtiny1614 hat keinen Taktausgang (CLKOUT nur bei Varianten ab 20 Pins).

MS1, MS2, SPREAD und STDBY sind per Steckjumper (J8 MS1, J9 MS2, J10 SPREAD, J11 STDBY; Pin 1 +5 V, Pin 2 Signal, Pin 3 GND) wahlweise auf GND oder +5 V gelegt. Alle vier Eingänge haben interne Pull-downs: ohne Jumper gilt Low.

| Pin | Low (GND oder offen) | High (+5 V) |
|---|---|---|
| MS1 | Bit 0 der UART-Adresse = 0 | Bit 0 = 1 |
| MS2 | Bit 1 der UART-Adresse = 0 | Bit 1 = 1 |
| SPREAD | `GCONF.en_SpreadCycle` wirkt wie gesetzt | `en_SpreadCycle` invertiert |
| STDBY | Normalbetrieb | Standby: interner Regler und alle Einheiten aus |

- **MS1/MS2:** UART-Adresse 0–3 (MS2 = Bit 1, MS1 = Bit 0). Ohne UART-Konfiguration bestimmen sie die Mikroschritte (MS2,MS1: 00 = 1/8, 01 = 1/32, 10 = 1/64, 11 = 1/16). Mit `GCONF.mstep_reg_select = 1` gilt stattdessen MRES.
- **SPREAD:** High kehrt die Wirkung von `GCONF.en_SpreadCycle` um (StealthChop ↔ SpreadCycle).
- **STDBY:** High schaltet den internen 5-V-Regler ab (ca. 2 mW bei 12 V). Der TMC antwortet dann nicht auf der UART. Laut Datenblatt (Kap. 3.6) müssen ENN und VREF im Standby Low sein; ENN wird hier aber über R6 auf +5 V gezogen. Nach dem Standby sind alle Register zurückgesetzt. Der Jumper auf +5 V taugt daher nur zum Messen des Standby-Stroms. Für einen echten Standby-Betrieb STDBY an einen ATtiny-Pin legen.
- Der High-Pegel muss VCC_IO (+5 V) sein, nie VS.
- Am sichersten ist je Signal eine 1×3-Stiftleiste (GND – Signal – +5 V). Bei einer 2×N-Leiste kann ein falsch gesteckter Jumper +5 V auf GND kurzschließen; dann einen Serienwiderstand 1–10 kΩ vorsehen.
- Die Stellungen lassen sich per UART im Register IOIN (0x06) zurücklesen, siehe [Firmware-Notizen](../../firmware/development-notes.md#konfigurations-jumper).

### VREF-Teiler mit Jumper

R13 und R14 (je 10 kΩ) teilen 5VOUT des TMC2226 auf ca. 2,5 V an VREF. Mit `GCONF.I_scale_analog = 1` (Werkszustand) skaliert VREF den Motorstrom: ab 2,5 V 100 %, darunter linear weniger (Datenblatt Kap. 9.1). R14 ist über die 1×3-Stiftleiste J12 angeschlossen:

```
5VOUT ── R13 ──┬── Pin 2 (VREF)
               │
     R14 ── Pin 1
      │
     GND ───── Pin 3
```

| Bestückung | VREF | Strom |
|---|---|---|
| Jumper 1–2 | 2,5 V (R14 aktiv) | 100 % |
| Kein Jumper | 5 V über R13 | 100 % |
| Widerstand Rx an Pin 2–3 | 5 V · Rx / (10 kΩ + Rx) | VREF / 2,5 V |
| Jumper 2–3 | 0 V | 0 % – Motor stromlos |

Richtwerte für Rx: 6,8 kΩ → 2,0 V (81 %), 4,7 kΩ → 1,6 V (64 %), 3,3 kΩ → 1,24 V (50 %). Unter ca. 1 V wird die Stromeinstellung ungenau. Das Datenblatt empfiehlt, R_sense so zu wählen, dass der Maximalstrom bei VREF 2,0–2,4 V erreicht wird.

Mit `GCONF.I_scale_analog = 0` nutzt der TMC die interne Referenz, VREF und der Jumper sind dann wirkungslos. Im Standby fällt VREF mit 5VOUT von selbst auf 0 V.

### Kontroll-LEDs der Versorgung

Zwei LEDs (0805) zeigen den Zustand der Versorgung (D4/R16 an VS, D5/R17 an +5V):

| LED | Anschluss | Vorwiderstand | Strom |
|---|---|---|---|
| VS | hinter dem Gleichrichter | 8,2 kΩ | ca. 1,1–2,0 mA bei VS 12–18 V |
| +5V | hinter dem Spannungsregler | 1 kΩ | ca. 3 mA (rot) bzw. 2 mA (grün/blau/weiß) |

- Für mehr Helligkeit: 4,7 kΩ an VS (ca. 3,4 mA bei 18 V, ca. 55 mW im Widerstand) bzw. 470 Ω an +5V.
- Die Werte für VS gehen von höchstens 18 V aus (Sperrspannung der SMBJ18A). Die Gleisspannung der eigenen Zentrale ist _offen_, siehe [TVS-Diode](#tvs-diode).
- Diagnose: beide aus – keine Gleisspannung; nur VS an – Spannungsregler defekt oder +5V kurzgeschlossen; beide an – Versorgung in Ordnung.

### DIAG an PA5

DIAG (Pin 15 des TMC2226) liegt direkt an PA5, mit R22 (10 kΩ) als Pull-down nach GND. Er ist ein Push-Pull-Ausgang mit VCC_IO-Pegel (5 V, Datenblatt Pin-Tabelle „DO“), Pegelwandler oder Pull-up sind nicht nötig.

High an DIAG bedeutet (Datenblatt Kap. 15.4, Bild 15.1):

- **Treiberfehler:** Übertemperatur (ot), Kurzschluss nach GND oder VS (s2g, s2vs), Unterspannung der Ladungspumpe (uv_cp). Bleibt gesetzt, bis ENN einmal High war (über PA4).
- **Stall (StallGuard4):** Impuls, wenn SG_RESULT unter 2 × SGTHRS fällt. Nur im StealthChop-Modus (SPREAD-Jumper auf GND, `en_SpreadCycle = 0`) und mit passend gesetztem TCOOLTHRS.

Ob DIAG bei abgeschaltetem TMC (STDBY, VS fehlt) definiert ist, sagt das Datenblatt nicht. R22 hält PA5 in diesem Fall auf Low. Treibt DIAG High, fließen ca. 0,5 mA durch R22.

Nutzen: Endlagenerkennung, damit der Motor nach dem mechanischen Anschlag nicht weiterläuft (siehe [Stummiforum-Threads](../../docs/stummiforum-threads.md)). Bei sehr langsamer Bewegung erzeugt der Motor wenig Gegen-EMK, das StallGuard-Signal wird schwach. Ob StallGuard bei der Stellgeschwindigkeit sicher auslöst, ist am PoC zu testen. Software: [Firmware-Notizen](../../firmware/development-notes.md#diag-an-pa5).

### STEP oder INDEX an PB0

PB0 ist über J15 (STEP/INDEX) wahlweise mit STEP oder INDEX des TMC2226 verbunden:

```
INDEX ── R21 1 kΩ ── Pin 1 ┐
                           ├─ Pin 2 ── PB0
STEP ──┬────────── Pin 3 ──┘
       R20 10 kΩ
       │
      GND
```

| Jumper | Betrieb |
|---|---|
| 2–3 | PB0 erzeugt die Schritte (TCA0 WO0 → STEP), Standard |
| 1–2 | Bewegung per UART über VACTUAL, PB0 zählt die Schritte über INDEX |

- **R20:** STEP hat als einziger Konfigurations- und Steuereingang keinen internen Pull-down (Datenblatt TMC2226, Pin-Tabelle: STEP „DI“, DIR „DI (pd)“). R20 hält STEP definiert auf Low: in Stellung 1–2 und während Reset und UPDI-Programmierung, wenn PB0 hochohmig ist.
- **R21:** Steckt der Jumper auf 1–2 und PB0 ist trotzdem als Ausgang geschaltet, treiben zwei Push-Pull-Ausgänge gegeneinander. R21 begrenzt den Strom auf ca. 5 mA.
- **INDEX:** Ausgang mit VCC_IO-Pegel (5 V). Funktion per GCONF: Werkszustand ein Impuls je 4 Vollschritte, `index_otpw = 1` Übertemperatur-Vorwarnung, `index_step = 1` wechselt bei jedem ausgeführten Schritt.
- Software: [Firmware-Notizen](../../firmware/development-notes.md#step-oder-index-an-pb0).

### Spannungsmessung VS an PA1

Optional misst der ATtiny die Versorgung VS über einen Spannungsteiler an PA1 (AIN1). J14 (MEAS_VS) verbindet den Teiler mit PA1:

```
VS ── R18 100 kΩ ──┬──────┬── J14 Pin 2 ┐
                   │      │             ├─ Jumper ── Pin 1 ── EXT_PA1
           R19 8,2 kΩ   C11 100 nF      ┘
                   │      │
GND ───────────────┴──────┘
```

- **Teiler:** 8,2 / 108,2 ≈ 1/13,2. Mit der internen 2,5-V-Referenz des ADC entspricht der Messbereich 0–33 V an VS, also auch die Klemmspannung der SMBJ18A (ca. 29 V). Auflösung bei 10 Bit: ca. 32 mV.
- **Querstrom:** ca. 0,17 mA bei 18 V, auch ohne Jumper.
- **C11:** Das Datenblatt des ATtiny1614 (Kap. ADC) nennt Quellen bis ca. 10 kΩ als optimal. C11 liefert die Ladung für den Sample-Kondensator, der Teiler wirkt damit niederohmig. Zeitkonstante ca. 0,8 ms, glättet auch kurze Einbrüche beim Polaritätswechsel des DCC-Signals. Am Teilerpunkt liegen höchstens ca. 2,5 V, die 50 V von C11 sind reichlich.
- **Schutz:** Fehlt R19 oder ist er unterbrochen, begrenzt R18 den Strom in die Schutzdiode des Pins: bei 30 V ca. 0,25 mA, unter der Grenze von ±1 mA (ATtiny1614-Datenblatt, Tab. 36-1). Eine Z-Diode ist nicht nötig.
- **Ohne Jumper:** PA1 ist frei für den EXT-Stecker (z. B. MOSI), ohne Pull-down durch R19.
- **Mit Jumper:** PA1 nur als Analogeingang nutzen. Hängt zusätzlich etwas am EXT-Stecker an PA1, verfälscht das die Messung. Wird PA1 versehentlich als Ausgang High geschaltet, ist das harmlos (ca. 0,6 mA durch R19), die Messung aber falsch.
- C11 sitzt am Teiler, nicht am Pin. Die Leitung über J14 zum ATtiny kurz halten.
- Software: [Firmware-Notizen](../../firmware/development-notes.md#spannungsmessung-vs).

### LED-Ausgang mit Onboard-LED

Der LED-Ausgang (Drain von Q1) liegt an der 1×3-Stiftleiste J13. Daran hängt wahlweise die externe LED oder per Jumper eine Onboard-LED:

| Pin | Signal |
|---|---|
| 1 | Drain Q1 (LED-Kathode) |
| 2 | Kathode Onboard-LED |
| 3 | +5V (LED-Anode) |

- Jumper 1–2: Onboard-LED am Ausgang.
- Jumper 2–3: Onboard-LED dunkel, harmlos.
- Externe LED an Pin 1 (Kathode) und Pin 3 (Anode), Mittelpin frei. Sie braucht weiterhin einen eigenen Vorwiderstand.
- Pin 1 und Pin 3 liegen nicht nebeneinander. Ein Jumper kann den Drain daher nicht direkt auf +5V legen (bei eingeschaltetem 2N7002K wäre das ein Kurzschluss).

Onboard-LED D3: Bauform 0805, Vorwiderstand R15 1 kΩ zwischen +5V und Anode. Das ergibt ca. 3 mA bei roter (Vf ≈ 2,0 V) und ca. 2 mA bei grüner, blauer oder weißer LED (Vf ≈ 3,0 V). Für mehr Helligkeit 470 Ω. Genaue Vf aus dem Datenblatt der bestellten LED.

### Gleiseingang ohne Zentrale

Für erste Tests reicht ein Labornetzteil mit 15–18 V Gleichspannung am Gleiseingang. DCC-Befehle erst, wenn UPDI, UART und Motor laufen.

## Offene Punkte

- [ ] Gleisspannung der DCC-EX-Zentrale messen, TVS-Diode danach bestätigen
- [ ] Nennstrom des Motors ermitteln, danach R_sense per Jumper wählen und für CTrack festlegen
- [ ] Fuses setzen (20 MHz, BOD 4,2 V) und mit Atmel-ICE auslesen
- [ ] Debug-Ausgabe über die TMC-UART testen, TMC-Register danach zurücklesen
- [ ] Pinbelegung des ATtiny1614 am PoC prüfen ([Vorschlag](../SlowThrowDecoder_CTrack/README.md#pinbelegung-vorschlag))
- [ ] D1: Footprint Vishay DFS – gegen das bestellte Bauteil prüfen.
- [ ] VREF per Jumper/Rx oder interne Referenz (GCONF.I_scale_analog) – am PoC testen, für CTrack festlegen – _offen_.
- [ ] UPDI-Serienwiderstand 470 Ω – Empfehlung von megaTinyCore prüfen.
- [ ] VS-Messung an PA1 mit Multimeter vergleichen, Korrekturfaktor ermitteln.
- [ ] Betrieb über VACTUAL mit Schrittzählung über INDEX (J15 auf 1–2) testen, danach STEP oder VACTUAL für CTrack festlegen.
- [ ] StallGuard bei Stellgeschwindigkeit testen (SG_RESULT per UART ablesen, SGTHRS und TCOOLTHRS einstellen).
- [ ] Konfigurations-Jumper MS1/MS2/SPREAD/STDBY testen: Stellung per IOIN zurücklesen, UART-Adresse prüfen.
- [ ] STDBY für CTrack: fest auf GND oder an einen ATtiny-Pin – _offen_.
- [ ] Platinenlayout in KiCad prüfen, danach Gerber- und Bohrdaten erzeugen
