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
| Mikrocontroller | ATtiny85, interner Oszillator 8 MHz |
| Schrittmotor-Treiber | Steckmodul im StepStick-/Pololu-Format |
| Mikroschritt | Jumper MS1–MS3 |
| LED-Ausgang | N-MOSFET, für Weichenlaterne oder Status-LED |
| Programmierung | ISP-Stecker, PROG-Jumper zum Anlernen der DCC-Adresse |
 
## Versionen
 
Zählweise siehe [`hardware/README.md`](../README.md#versionierung).
 
| Version | Datum | Änderungen |
|---|---|---|
| v1.0 | _in Entwicklung_ | Erste eigene Version, Weiterentwicklung des Prototyps [WeichenDecoder Rev B v2.1](../archiv/) |
 
## Entwicklungsnotizen v1.0
 
### Mikrocontroller: ATtiny1614 statt ATtiny85 (in Prüfung)
 
Für v1.0 wird der Wechsel vom ATtiny85 auf den **ATtiny1614** (tinyAVR 1-Serie) geprüft.
 
#### Gründe
 
- **Mehr Pins:** 11 I/O statt 5 – Platz für Endlagensensor (z. B. Hall-Sensor am Schlitten), DIAG des Treibers, getrennte PROG- und DIR-Pins und eine Stellungsrückmeldung.
- **Mehr Speicher:** 16 KB Flash / 2 KB RAM statt 8 KB / 512 B. Die bestehende Firmware belegt auf dem ATtiny85 rund 6,4 KB.
- **UPDI statt ISP:** Programmierung über einen Pin, mit USB-Seriell-Adapter und Widerstand (SerialUPDI). Kalibrierter interner Oszillator, keine Takt-Fuses mehr.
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
## Stückliste (v1.0)
 
> Stand: Bestückung des Prototyps (Rev B v2.1). Wird mit der Festlegung des Mikrocontrollers angepasst.
 
| Bauteil | Wert | Gehäuse | Verwendeter Typ |
|---|---|---|---|
| U1 | ATtiny85-20SU | SO-8 EIAJ (208 mil) | Microchip ATTINY85-20SU |
| IC1 | LDO 5 V | SOT-223 | onsemi NCP1117ST50T3G (max. 20 V Eingang) |
| B2 | Brückengleichrichter 1 A / 1000 V | DFS | Vishay DF10S |
| Q1 | N-MOSFET | SOT-23 | onsemi 2N7002K |
| C1, C2, C5 | 100 nF / 50 V X7R | 0805 | Samsung CL21B104KBCNNNC |
| C3 | 33 µF / 35 V Tantal | 7343 (Bauform D) | AVX TPS-Serie |
| C4 | 10 µF / 16 V Tantal | 3216 (Bauform A) auf 3528-Pads (Bauform B) | AVX TAJ-Serie |
| R1 | 1 kΩ | _offen_ | |
| R9 | 22 kΩ | _offen_ | |
| U$5 | Schrittmotor-Treibermodul | StepStick | A4988 (Alternativen siehe unten) |
| – | Buchsenleiste 1×8 | 2,54 mm | 2 Stück für das Treibermodul |
| – | Stiftleiste + Jumper | 2,54 mm | MS1–MS3, PROG |
 
### Hinweise zur Bauteilwahl
 
- **IC1:** Der originale AMS1117 ist nur bis 15 V Eingangsspannung spezifiziert. Der NCP1117 (20 V) hat bei 18–20 V gleichgerichteter Gleisspannung mehr Reserve. Die tatsächliche Spannung an der eigenen Anlage messen.
- **C3:** Im Original 47 µF / 25 V. Hier 35 V für mehr Spannungsreserve beim Tantal; 33 µF senken außerdem den Einschaltstrom, wenn viele Decoder am Gleis hängen.
- **C4:** Die 1117-Regler brauchen am Ausgang einen Kondensator mit etwas ESR für stabilen Betrieb – Tantal verwenden, keinen Keramik-Kondensator.
- **Q1:** SOT-23-Ersatz für den BS170 (TO-92). Pinbelegung SOT-23: 1 = Gate, 2 = Source, 3 = Drain.
## Schrittmotor-Treibermodule
 
| | A4988 | DRV8825 | TMC2208 | TMC2209 |
|---|---|---|---|---|
| Motorspannung | 8–35 V | 8,2–45 V | 4,75–36 V | 4,75–29 V |
| Jumper für 1/8-Schritt (`MODE 8`) | MS1 + MS2 | MS1 + MS2 | keine | keine |
| Strom aus Vref | Vref / (8 · R_sense) | ≈ Vref × 2 | I_rms ≈ Vref × 0,71 | I_rms ≈ Vref × 0,71 |
| Start-Vref (Mini-Stepper) | 0,22 V | ≈ 0,15–0,2 V | ≈ 0,3 V | ≈ 0,3 V |
| Geräusch | hörbar | hörbar | sehr leise | sehr leise |
 
- Vref immer **vor** dem Anschließen des Motors einstellen.
- Motor nie unter Spannung an- oder abstecken.
- Modul nach den Pinnamen (EN, VMOT …) ausrichten, nicht nach der Lage des Potis.
- TMC-Module: Pinbelegung an den Positionen RESET/SLEEP/MS3 (PDN_UART, CLK) im Datenblatt des Herstellers prüfen.
## Inbetriebnahme
 
1. Ohne U1 und Treibermodul: 15–18 V Gleichspannung an den Gleiseingang, V+ und 5 V prüfen
2. ATtiny programmieren (Fuses + Firmware, siehe [`firmware/`](../../firmware/))
3. Treibermodul **ohne Motor** einsetzen, Vref einstellen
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
 
[GNU LGPL 2.1](../../LICENSE) – abgeleitet vom ATTiny Mini Stepper (Platine 552) aus der [MobaLedLib](https://github.com/Hardi-St/MobaLedLib_Docu), © 2021 Hardi Stengelin und Dominik.
 
