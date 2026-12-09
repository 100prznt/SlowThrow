<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/slowthrow-logo-dark.svg">
  <img src="../../docs/logo/slowthrow-logo.svg" alt="SlowThrow" height="64">
</picture>

# Proof of Concept – Stückliste

Erster Testaufbau für den CTrack-Decoder v1.0 mit ATtiny1614 und TMC2226 (siehe [Entwicklungsnotizen](../SlowThrowDecoder_CTrack/README.md#entwicklungsnotizen-v10)). Aufbau auf einer kleinen eigenen Testplatine, noch ohne Rücksicht auf die Platinenform für die Weiche.

Schaltplan: KiCad-Projekt in diesem Ordner, siehe [`README.md`](README.md).

## Ziele

- ATtiny1614 per UPDI programmieren, NmraDcc unter megaTinyCore lauffähig
- TMC2226 per UART konfigurieren und Register zurücklesen
- Mini-Linear-Stepper mit StealthChop fahren, Motorstrom über R_sense und IRUN prüfen
- StallGuard4 am Anschlag testen
- Versorgung aus dem Gleis mit Überspannungsschutz

## Zu bestellen

| Anz. | Bauteil | Typ | Gehäuse | Hinweis |
|---|---|---|---|---|
| 2 | Mikrocontroller | Microchip ATTINY1614-SSNR | SOIC-14 schmal | einer als Reserve |
| 2 | Schrittmotor-Treiber | ADI Trinamic TMC2226-SA | HTSSOP-28 | einer als Reserve |
| je 4 | Sense-Widerstand | 0,68 Ω / 0,75 Ω / 1,0 Ω, 1 %, Dickschicht, ≥ 0,25 W | 1206 | für ca. 0,33 / 0,30 / 0,23 A RMS; zwei pro Aufbau |
| 2 | TVS-Diode | SMBJ18A (unidirektional) | SMB | Werte im Datenblatt prüfen, siehe Hinweis unten |

## Aus dem Prototyp oder vorhanden

| Anz. | Bauteil | Typ | Hinweis |
|---|---|---|---|
| 1 | Brückengleichrichter | Vishay DF10S | wie Prototyp |
| 1 | Spannungsregler 5 V | onsemi NCP1117ST50T3G | max. 20 V Eingang |
| 1 | MOSFET LED-Ausgang | onsemi 2N7002K | |
| 1 | Mini-Linear-Stepper | 15 mm, M3-Spindel | Nennstrom und Schritte/Umdrehung _offen_ |
| 1 | Taster | beliebig | PROG |
| 1 | LED mit Vorwiderstand | beliebig | Weichenlaterne / Status |

## Kondensatoren und Widerstände

Standardwerte, die vermutlich vorhanden sind. Spannungsfestigkeit beachten: alles an VS bzw. hinter dem Gleichrichter mindestens 35 V, besser 50 V.

| Anz. | Wert | Spannung | Einsatz |
|---|---|---|---|
| 1 | 22 nF, X7R | 50 V | TMC2226 Ladungspumpe CPO–CPI |
| 1 | 100 nF, X7R | 50 V | TMC2226 VCP nach VS |
| 1 | 2,2–4,7 µF, X7R | ≥ 6,3 V | TMC2226 5VOUT |
| 2 | 100 nF, X7R | 50 V | TMC2226 VS (Pin 3 und 26) |
| 1 | ≥ 47 µF Elko oder Tantal | ≥ 35 V | VS bzw. hinter dem Gleichrichter |
| 1 | 10 µF Tantal | ≥ 10 V | NCP1117 Ausgang (braucht etwas ESR, kein Keramik) |
| 3 | 100 nF, X7R | ≥ 16 V | ATtiny1614 VCC, NCP1117 Eingang, TMC2226 VCC_IO |
| 1 | 22 kΩ | – | DCC-Eingang zum ATtiny, Variante A |
| 1 | 47 kΩ | – | DCC-Eingang zum ATtiny, Variante B |
| 1 | Stiftleiste 1 × 3 + Jumper | Raster 2,54 mm | Auswahl des DCC-Eingangswiderstands |
| 1 | 1 kΩ | – | UART: TXD des ATtiny zu PDN_UART |
| 1 | 10 kΩ | – | Pull-up ENN (Endstufe aus bis zur Konfiguration) |
| 2 | 10 kΩ | – | Spannungsteiler 5VOUT → VREF (ca. 2,5 V); nur nötig, wenn VREF genutzt wird (GCONF.I_scale_analog), sonst VREF auf GND – _offen_ |
| 1 | 100 kΩ | – | Pull-down Gate 2N7002K (LED aus während Reset und Programmierung) |
| 1 | 470 Ω | – | UPDI-Serienwiderstand am Programmieranschluss (optional, Empfehlung von megaTinyCore prüfen) |

## Hinweise

### Exposed Pad des TMC2226

Das Exposed Pad ist laut Datenblatt nicht nur Kühlfläche, sondern GND für Endstufe und Analogteil. Auf der Testplatine:

- Pad mit mehreren Vias auf eine GND-Fläche auf der Unterseite anbinden.
- Für Handlötung zusätzlich eine große Durchkontaktierung (ca. 1–1,5 mm) unter dem Pad vorsehen, durch die von der Rückseite Lot eingebracht wird. Alternativ mit Heißluft löten.
- Sense-Widerstände nah an BRA/BRB, jeder mit eigener GND-Anbindung (siehe Layout-Hinweise im Datenblatt, Kapitel 21).

### Sense-Widerstände

Bei 0,3 A RMS fallen in einem 0,75-Ω-Widerstand rechnerisch ca. 0,07 W an, bei Spitzenstrom im Stillstand ohne Stromabsenkung ca. 0,13 W. Ein 0805 (meist 0,125 W) wäre damit an der Grenze; 1206 mit 0,25 W hat ausreichend Reserve.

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
- [ ] Nennstrom des Motors ermitteln, danach R_sense festlegen
- [ ] Fuses setzen (20 MHz, BOD 4,2 V) und mit Atmel-ICE auslesen
- [ ] Debug-Ausgabe über die TMC-UART testen, TMC-Register danach zurücklesen
- [ ] Pinbelegung des ATtiny1614 am PoC prüfen ([Vorschlag](../SlowThrowDecoder_CTrack/README.md#pinbelegung-vorschlag))
