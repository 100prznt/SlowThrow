# Proof of Concept – Stückliste

Erster Testaufbau für den CTrack-Decoder v1.0 mit ATtiny1614 und TMC2226 (siehe [Entwicklungsnotizen](README.md#entwicklungsnotizen-v10)). Aufbau auf Steckbrett oder Lochraster mit Adapterplatinen, noch ohne eigene Platine.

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
| 2 | Adapterplatine | SOIC-14 auf DIP, Raster 1,27 mm | – | für den ATtiny1614 |
| 2 | Adapterplatine | TSSOP-28 auf DIP, Raster 0,65 mm, **mit Pad für das Exposed Pad** | – | siehe Hinweis unten |
| je 4 | Sense-Widerstand | 0,68 Ω / 0,75 Ω / 1,0 Ω, 1 %, Dickschicht | 1206 | für ca. 0,33 / 0,30 / 0,23 A RMS; zwei pro Aufbau |
| 2 | TVS-Diode | SMBJ18A (unidirektional) | SMB | Werte im Datenblatt prüfen, siehe Hinweis unten |
| 1 | USB-Seriell-Adapter | z. B. CH340 oder CP2102, 3,3/5 V | – | für SerialUPDI, falls nicht vorhanden |
| 1 | Schottky-Diode | z. B. 1N5819 oder BAT43 | – | für SerialUPDI (alternativ 4,7 kΩ) |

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
| 2 | 100 nF, X7R | ≥ 16 V | ATtiny1614 VCC, NCP1117 Eingang |
| 1 | 22 kΩ | – | DCC-Eingang zum ATtiny |
| 1 | 1 kΩ | – | UART: TXD des ATtiny zu PDN_UART |
| 1 | 10 kΩ | – | Pull-up ENN (Endstufe aus bis zur Konfiguration) |
| 1 | 470 Ω | – | UPDI-Serienwiderstand am Programmieranschluss (optional, Empfehlung von megaTinyCore prüfen) |

## Hinweise

### Exposed Pad des TMC2226

Das Exposed Pad ist laut Datenblatt nicht nur Kühlfläche, sondern GND für Endstufe und Analogteil. Es muss auch im Testaufbau verbunden sein. Viele TSSOP-28-Adapter haben kein Pad in der Mitte – beim Kauf darauf achten oder ein Loch in den Adapter bohren und das Pad von der Rückseite mit Draht und Lot an GND anbinden. Zum Löten Heißluft verwenden.

Alternative ohne Adapter: das Breakout-Board TMC2226-BOB des Herstellers (25 × 25 mm, im Datenblatt gelistet). Bestückung und Sense-Widerstände des Boards sind _offen_ und vor dem Kauf zu prüfen.

### TVS-Diode

- Die TVS-Diode sitzt hinter dem Gleichrichter parallel zu VS.
- Ihre Sperrspannung (V_RWM) muss über der gleichgerichteten Gleisspannung liegen, die Klemmspannung unter 32 V (Grenzwert TMC2226 mit induktiver Last).
- Für die SMBJ18A gelten nach Datenblatt des Herstellers ca. V_RWM 18 V und Klemmspannung ca. 29 V beim maximalen Impulsstrom – **Werte vor der Bestellung prüfen**.
- Liegt die Gleisspannung der eigenen Zentrale höher, passt die SMBJ18A nicht. Die Gleisspannung der DCC-EX-Zentrale ist _offen_ und vorher zu messen.

### UPDI-Programmierung

SerialUPDI nach megaTinyCore: USB-Seriell-Adapter, TX über Schottky-Diode (Kathode zu TX) oder 4,7 kΩ mit RX verbunden, RX an UPDI. Details in der Dokumentation von megaTinyCore.

### Gleiseingang ohne Zentrale

Für erste Tests reicht ein Labornetzteil mit 15–18 V Gleichspannung am Gleiseingang. DCC-Befehle erst, wenn UPDI, UART und Motor laufen.

## Offene Punkte

- [ ] Gleisspannung der DCC-EX-Zentrale messen, TVS-Diode danach bestätigen
- [ ] Nennstrom des Motors ermitteln, danach R_sense festlegen
- [ ] Pinbelegung des ATtiny1614 für den PoC festlegen
