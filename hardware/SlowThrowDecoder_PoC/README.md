<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/slowthrow-logo-dark.svg">
  <img src="../../docs/logo/slowthrow-logo.svg" alt="SlowThrow" height="64">
</picture>

# PoC - ATtiny1614 mit TMC2226

Testplatine (Proof of Concept) für den CTrack-Decoder v1.0 mit ATtiny1614 und TMC2226. Erster Testaufbau, noch ohne Rücksicht auf die Platinenform für die Weiche. Hintergrund in den [Entwicklungsnotizen](../SlowThrowDecoder_CTrack/README.md#entwicklungsnotizen-v10).

Stückliste: [`bom.md`](bom.md)

Schaltplan als PDF: [`SlowThrowDecoder_PoC_v1.0_schematics.pdf`](SlowThrowDecoder_PoC_v1.0_schematics.pdf)

## Ziele

- ATtiny1614 per UPDI programmieren, NmraDcc unter megaTinyCore lauffähig
- TMC2226 per UART konfigurieren und Register zurücklesen
- Mini-Linear-Stepper mit StealthChop fahren, Motorstrom über R_sense und IRUN prüfen
- StallGuard4 am Anschlag testen
- Versorgung aus dem Gleis mit Überspannungsschutz

## Stand

| Version | Inhalt |
|---|---|
| v1.0 | Schaltplan und Platine; ERC, DRC und Abgleich Schaltplan–Platine ohne Fehler; Layout noch nicht geprüft |

## Projekt

- KiCad 10, angelegt aus der Vorlage `RCA_Projektvorlage` (Rca.KiCadTemplates), Zeichnungsrahmen im Projekt eingebettet.
- Symbole ATtiny1614 (`rca_Controller:ATtiny1614-SS`) und TMC2226 (`rca_Power:TMC2226-SA`) aus [Rca.KiCadLibs](https://github.com/100prznt/Rca.KiCadLibs), eingebunden über `${RCA_LIB}`.
- Footprint der Motor-Lötpads (`rca_Connectors_Board:SolderPads_1x04_P2.54mm_SMD`) aus Rca.KiCadLibs, Logos aus `rca_Logos` und `../libs/SlowThrow_Logo`.
- Alle übrigen Symbole und Footprints aus den KiCad-Standardbibliotheken.

## Schaltungsblöcke

| Block | Bauteile | Hinweis |
|---|---|---|
| Versorgung | J1 (Schraubklemme RM 5,08), D1 DF10S, D2 SMBJ18A, C1–C3, U1 NCP1117-5.0 | VS ungeregelt hinter dem Gleichrichter, +5V für ATtiny und VCC_IO |
| DCC-Eingang | R1 22 kΩ, R2 47 kΩ, JP1 | Jumper wählt den Vorwiderstand zu PA7 |
| Mikrocontroller | U2 ATtiny1614, C4 | Pinbelegung siehe [CTrack-README](../SlowThrowDecoder_CTrack/README.md) |
| TMC2226 | U3, C5–C10, R5 UART, R6 ENN, R13/R14 VREF | MS1/MS2 = GND → UART-Adresse 0 |
| Sense-Widerstände | R7–R9 (Spule A), R10–R12 (Spule B), JP2, JP3 | per Jumper wählbar, siehe [Sense-Widerstände](#sense-widerstände) |
| LED, Taster | Q1 2N7002K, R3, J2, SW1 | LED-Anode an +5V, Vorwiderstand an der LED |
| Anschlüsse | J3 UPDI, J4 EXT (PA1/PA2), J5 DEBUG (PDN_UART), J6 Motor (Stiftleiste), J7 Motor (SMD-Lötpads) | J6 und J7 parallel |

## Platine

| Merkmal | Wert |
|---|---|
| Größe | 75 × 55 mm, 2 Lagen, 4 × M3 in den Ecken |
| Bestückung | alle SMD-Bauteile oben (Hotplate), THT: Schraubklemme, Stiftleisten, Taster, Elko |
| Leiterbahnen | 0,25 mm; 0,4 mm für VS, GND, Gleis, Motor und Sense |
| Vias | 0,6/0,3 mm, für VS, GND, Motor und Sense 0,8/0,4 mm |
| Abstand | min. 0,15 mm (TMC2226-Pins im Raster 0,65 mm) |
| GND | Fläche auf beiden Lagen, Exposed Pad des TMC2226 mit Thermal-Vias zur Unterseite |
| Bestückungsdruck | oben Referenzen und Anschlussbelegung; unten SlowThrow- und RCA-Logo, Version, Tabelle der Jumper JP1–JP3 |

Platzierung von Hand, Routing mit dem Autorouter Freerouting. Vor der Bestellung in KiCad prüfen, vor allem die Wege von VS-Kondensatoren und Sense-Widerständen zum TMC2226.

Schaltplan und Platine werden von den Skripten in [`tools/kicad_poc`](../../tools/kicad_poc/) erzeugt.

| Oberseite | Unterseite (von unten gesehen) |
|---|---|
| ![Oberseite](SlowThrowDecoder_PoC_top.png) | ![Unterseite](SlowThrowDecoder_PoC_bottom.png) |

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

- Zweipoliger Messpunkt bzw. Stiftleiste an der UART-Leitung: **GND** und **PDN_UART** (Seite TMC, hinter dem 1-kΩ-Widerstand).
- Nur FTDI-RX anschließen, FTDI-TX bleibt frei. Sonst treiben FTDI und ATtiny gegeneinander.
- FTDI-Adapter mit 5-V-Pegel verwenden oder prüfen, ob der RX-Eingang 5 V verträgt.
- Baudrate gemeinsam mit dem TMC, z. B. 115200 Bd. Nur Text ausgeben, keine Binärdaten.
- Hintergrund und Regeln für die Software: [Firmware-Notizen](../../firmware/development-notes.md#debug-ausgabe-über-die-tmc-uart).

PA1 und PA2 sind damit frei. Auf der Testplatine auf eine Stiftleiste führen (GND, 5 V, PA1, PA2), für spätere Versuche mit Spannungsmessung und Endlagensensor.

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

### Gleiseingang ohne Zentrale

Für erste Tests reicht ein Labornetzteil mit 15–18 V Gleichspannung am Gleiseingang. DCC-Befehle erst, wenn UPDI, UART und Motor laufen.

## Offene Punkte

- [ ] Gleisspannung der DCC-EX-Zentrale messen, TVS-Diode danach bestätigen
- [ ] Nennstrom des Motors ermitteln, danach R_sense per Jumper wählen und für CTrack festlegen
- [ ] Fuses setzen (20 MHz, BOD 4,2 V) und mit Atmel-ICE auslesen
- [ ] Debug-Ausgabe über die TMC-UART testen, TMC-Register danach zurücklesen
- [ ] Pinbelegung des ATtiny1614 am PoC prüfen ([Vorschlag](../SlowThrowDecoder_CTrack/README.md#pinbelegung-vorschlag))
- [ ] D1: Footprint Vishay DFS – gegen das bestellte Bauteil prüfen.
- [ ] VREF-Teiler R13/R14 oder interne Referenz (GCONF.I_scale_analog) – _offen_.
- [ ] UPDI-Serienwiderstand 470 Ω – Empfehlung von megaTinyCore prüfen.
- [ ] Platinenlayout in KiCad prüfen, danach Gerber- und Bohrdaten erzeugen
