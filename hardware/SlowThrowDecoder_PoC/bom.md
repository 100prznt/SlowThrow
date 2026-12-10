<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/slowthrow-logo-dark.svg">
  <img src="../../docs/logo/slowthrow-logo.svg" alt="SlowThrow" height="64">
</picture>

# PoC – Stückliste

Bauteile für die Testplatine. Schaltplan, Ziele und Hinweise: [`README.md`](README.md).

## Zu bestellen

| Anz. | Bauteil | Typ | Gehäuse | Hinweis |
|---|---|---|---|---|
| 2 | Mikrocontroller | Microchip ATTINY1614-SSNR | SOIC-14 schmal | einer als Reserve |
| 2 | Schrittmotor-Treiber | ADI Trinamic TMC2226-SA | HTSSOP-28 | einer als Reserve |
| je 4 | Sense-Widerstand | 1,0 Ω / 2,2 Ω / 3,3 Ω, 1 %, Dickschicht, ≥ 0,25 W | 1206 | je Spule 1,0 Ω fest, 2,2 Ω und 3,3 Ω per Jumper parallel; zwei pro Aufbau, siehe [README](README.md#sense-widerstände) |
| 2 | TVS-Diode | SMBJ18A (unidirektional) | SMB | Werte im Datenblatt prüfen, siehe [Hinweis](README.md#tvs-diode) |

## Aus dem Prototyp oder vorhanden

| Anz. | Bauteil | Typ | Hinweis |
|---|---|---|---|
| 1 | Brückengleichrichter | Vishay DF10S | wie Prototyp |
| 1 | Spannungsregler 5 V | onsemi NCP1117ST50T3G | max. 20 V Eingang |
| 1 | MOSFET LED-Ausgang | onsemi 2N7002K | |
| 1 | Mini-Linear-Stepper | 15 mm, M3-Spindel | Nennstrom und Schritte/Umdrehung _offen_ |
| 1 | Taster | beliebig | PROG |
| 1 | LED mit Vorwiderstand | beliebig | Weichenlaterne / Status |
| 1 | LED 0805 | Farbe _offen_ | Onboard-LED am LED-Ausgang, per Jumper zuschaltbar, Referenz _offen_ |
| 2 | LED 0805 | Farbe _offen_ | Kontroll-LEDs an VS und +5V, Referenzen _offen_, siehe [README](README.md#kontroll-leds-der-versorgung) |

## Kondensatoren und Widerstände

Standardwerte, die vermutlich vorhanden sind. Spannungsfestigkeit beachten: alles an VS bzw. hinter dem Gleichrichter mindestens 35 V, besser 50 V.

| Anz. | Wert | Spannung | Einsatz |
|---|---|---|---|
| 1 | 22 nF, X7R | 50 V | TMC2226 Ladungspumpe CPO–CPI |
| 1 | 100 nF, X7R | 50 V | TMC2226 VCP nach VS |
| 1 | 100 nF, X7R | 50 V | C11, Spannungsmessung VS (Teilerpunkt) |
| 1 | 2,2–4,7 µF, X7R | ≥ 6,3 V | TMC2226 5VOUT |
| 2 | 100 nF, X7R | 50 V | TMC2226 VS (Pin 3 und 26) |
| 1 | ≥ 47 µF Elko oder Tantal | ≥ 35 V | VS bzw. hinter dem Gleichrichter |
| 1 | 10 µF Tantal | ≥ 10 V | NCP1117 Ausgang (braucht etwas ESR, kein Keramik) |
| 3 | 100 nF, X7R | ≥ 16 V | ATtiny1614 VCC, NCP1117 Eingang, TMC2226 VCC_IO |
| 1 | 22 kΩ | – | DCC-Eingang zum ATtiny, Variante A |
| 1 | 47 kΩ | – | DCC-Eingang zum ATtiny, Variante B |
| 1 | Schraubklemme 2-polig | Raster 5,08 mm | Gleisanschluss J1 (Footprint Phoenix MKDS 1,5/2-5,08) |
| 1 | Stiftleiste 1 × 3 + Jumper | Raster 2,54 mm | Auswahl des DCC-Eingangswiderstands |
| 2 | Stiftleiste 2 × 2 + 2 Jumper | Raster 2,54 mm | Auswahl der Sense-Widerstände (JP2, JP3) |
| 1 | Stiftleiste 1 × 3 + Jumper | Raster 2,54 mm | VREF: R14 zuschalten oder externen Widerstand stecken, Referenz _offen_ |
| 1 | Stiftleiste 1 × 3 + Jumper | Raster 2,54 mm | LED-Ausgang: externe LED an Pin 1/3 oder Onboard-LED per Jumper 1–2, siehe [README](README.md#led-ausgang-mit-onboard-led) |
| 1 | Stiftleiste 1 × 2 + Jumper | Raster 2,54 mm | J14 MEAS_VS: Spannungsteiler an PA1, siehe [README](README.md#spannungsmessung-vs-an-pa1) |
| 1 | Stiftleiste 1 × 3 + Jumper | Raster 2,54 mm | J15 STEP/INDEX: PB0 an STEP (2–3) oder INDEX (1–2), siehe [README](README.md#step-oder-index-an-pb0) |
| 1 | Stiftleiste 1 × 3 | Raster 2,54 mm | J16 UART: Mithören der TMC-UART und Debug-Ausgabe, siehe [README](README.md#uart-mithören-j16) |
| 4 | Stiftleiste 1 × 3 + Jumper | Raster 2,54 mm | Konfiguration TMC2226: MS1, MS2, SPREAD, STDBY (GND/+5 V), Referenzen _offen_, siehe [README](README.md#konfigurations-jumper-des-tmc2226) |
| 1 | 1 kΩ | – | UART: TXD des ATtiny zu PDN_UART |
| 1 | 10 kΩ | – | Pull-up ENN (Endstufe aus bis zur Konfiguration) |
| 1 | 10 kΩ | – | R20, Pull-down STEP |
| 1 | 1 kΩ | – | R21, Serienwiderstand INDEX zu J15 |
| 2 | 10 kΩ | – | Spannungsteiler 5VOUT → VREF (R13/R14, ca. 2,5 V); R14 per Jumper trennbar, siehe [README](README.md#vref-teiler-mit-jumper) |
| 1 | 1 kΩ | – | Vorwiderstand Onboard-LED (470 Ω für mehr Helligkeit), Referenz _offen_ |
| 1 | 1 kΩ | – | Vorwiderstand Kontroll-LED +5V (470 Ω für mehr Helligkeit), Referenz _offen_ |
| 1 | 100 kΩ, 1 % | – | R18, Spannungsteiler VS-Messung (oben) |
| 1 | 8,2 kΩ, 1 % | – | R19, Spannungsteiler VS-Messung (unten) |
| 1 | 8,2 kΩ | – | Vorwiderstand Kontroll-LED VS (4,7 kΩ für mehr Helligkeit), Referenz _offen_ |
| 1 | 100 kΩ | – | Pull-down Gate 2N7002K (LED aus während Reset und Programmierung) |
| 1 | 470 Ω | – | UPDI-Serienwiderstand am Programmieranschluss (optional, Empfehlung von megaTinyCore prüfen) |
