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
| Schrittmotor-Treiber | Treiber-IC im HTSSOP-28 (TMC2226 oder DRV8434A, siehe Entwicklungsnotizen) |
| Mikroschritt | _offen_ (abhängig vom Treiber-IC) |
| LED-Ausgang | N-MOSFET, für Weichenlaterne oder Status-LED |
| Programmierung | ISP-Stecker, PROG-Jumper zum Anlernen der DCC-Adresse |

## Versionen

| Version | Datum | Änderungen |
|---|---|---|
| v1.0 | _in Entwicklung_ | Erste eigene Version, Weiterentwicklung des Prototyps [WeichenDecoder Rev B v2.1](../archiv/) |

## Entwicklungsnotizen v1.0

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

#### Offene Punkte

- [ ] NmraDcc-Unterstützung für den ATtiny1614 unter megaTinyCore prüfen (DCC-Eingang, Interrupt-Zuordnung)
- [ ] Pinbelegung festlegen (DCC, STEP, DIR, ENABLE, LED, PROG, Endlagensensor, Rückmeldung)
- [ ] Firmware von Hardis ATTiny_Mini_Stepper auf megaTinyCore portieren
- [ ] Bezugsquelle festlegen – Reichelt führt den ATtiny1614 nicht (DigiKey, Mouser, RS, LCSC)
- [ ] UPDI-Anschluss auf der Platine vorsehen (GND, VCC, UPDI)
- [ ] Endlagenerkennung: Im Forum wird berichtet, dass der Motor nach dem mechanischen Anschlag weiterläuft und manchmal hängen bleibt. Optionen: Hall-Sensor am Schlitten, DIAG-Ausgang des Treibers oder StallGuard beim TMC2226
- [ ] PROG so platzieren, dass er nicht versehentlich ausgelöst wird (beim Prototyp reicht eine Berührung mit dem Finger), und in der Firmware nur einen eindeutigen Tastendruck auswerten

Hintergrund zu diesen Punkten: [Auswertung der Stummiforum-Threads](../../docs/stummiforum-threads.md)

### Schrittmotor-Treiber: Treiber-IC statt Steckmodul (in Prüfung)

Für v1.0 soll der Treiber fest auf der Platine sitzen statt als Steckmodul. In der engeren Wahl sind zwei ICs im HTSSOP-28-Gehäuse. Favorit ist der **TMC2226**.

#### Vergleich

| | TMC2226 | DRV8434A |
|---|---|---|
| Hersteller | ADI Trinamic | Texas Instruments |
| Versorgungsspannung | 4,75–29 V | 4,5–48 V |
| Strommessung | externe Sense-Widerstände (oder intern) | integriert, Vollausschlag 2,5 A |
| Geräusch | StealthChop2, praktisch lautlos | Smart Tune, leise, aber hörbar |
| Konfiguration | Pins (Standalone) oder UART | Pins bzw. Widerstände |
| Endlagenerkennung | StallGuard4, DIAG-Ausgang, Schwelle per UART | Stall Detection, Details im Datenblatt prüfen |
| Gehäuse | HTSSOP-28 mit Exposed Pad | HTSSOP-28 mit Exposed Pad |

#### Gründe für den TMC2226

- **Kleiner Motorstrom:** Der Mini-Linear-Stepper läuft am A4988-Modul mit Vref 0,22 V, je nach Sense-Widerstand des Moduls (0,1 bzw. 0,068 Ω) also mit ca. 0,28–0,4 A. Der Nennstrom des Motors ist _offen_. Beim TMC2226 lassen sich die Sense-Widerstände passend zum Motor wählen, die Stromregelung nutzt dann ihre volle Auflösung. Beim DRV8434A läge der Strom bei etwa 11–16 % des festen Vollausschlags, Regelung und Mikroschritt-Kurve werden dort ungenauer.
- **Geräusch:** Der Antrieb sitzt direkt in der Weiche, die als Resonanzkörper wirkt. StealthChop passt zum langsamen, vorbildgerechten Umstellen.
- **Endlagenerkennung:** StallGuard und DIAG-Ausgang sind eine der Optionen aus den offenen Punkten zum Mikrocontroller. Ob StallGuard bei diesem kleinen Motor und geringem Strom zuverlässig auslöst, ist _offen_ und muss am Prototyp getestet werden.
- **Pins:** Für UART genügt eine Leitung (PDN_UART). Die USART des ATtiny1614 unterstützt einen One-Wire-Modus. Bibliotheken wie TMCStepper sind für 16 KB Flash zu groß; die wenigen benötigten Register (GCONF, IHOLD_IRUN, CHOPCONF, SGTHRS) werden direkt beschrieben.

#### Gründe für den DRV8434A

- **Spannungsreserve:** 48 V statt 29 V. Die gleichgerichtete Gleisspannung liegt bei ca. 18–22 V, Spitzen beim Ein- und Ausschalten oder bei Kurzschlüssen am Gleis können darüber liegen.
- **Keine Konfiguration per Firmware:** Alle Einstellungen über Pins.
- **Preis:** etwas günstiger.

#### Löten

Bei beiden Gehäusen muss das Exposed Pad unter dem Chip mit GND verlötet sein. Mit dem Lötkolben geht das nur über eine große Durchkontaktierung unter dem Pad, durch die von der Rückseite Lot eingebracht wird. Sonst Heißluft oder Reflow-Platte.

#### Offene Punkte

- [ ] Datenblätter prüfen, vor allem Stall Detection und Stromgenauigkeit des DRV8434A bei kleinem Strom
- [ ] Nennstrom des Motors ermitteln, danach Sense-Widerstände (TMC2226) bzw. VREF (DRV8434A) festlegen
- [ ] Beim TMC2226: Überspannungsschutz am Gleiseingang (TVS-Diode, z. B. SMBJ24A) und ausreichende Kapazität hinter dem Gleichrichter vorsehen
- [ ] Beim TMC2226: Standalone-Betrieb oder UART festlegen
- [ ] StallGuard bzw. Stall Detection mit dem Mini-Linear-Stepper testen
- [ ] Footprint mit Durchkontaktierung unter dem Exposed Pad für Handlötung vorsehen
- [ ] Preis und Verfügbarkeit beider ICs prüfen

## Inbetriebnahme

1. Ohne Mikrocontroller: 15–18 V Gleichspannung an den Gleiseingang, V+ und 5 V prüfen
2. ATtiny programmieren (Fuses + Firmware, siehe [`firmware/`](../../firmware/))
3. Motorstrom einstellen (abhängig vom Treiber-IC, _offen_)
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

