# Archiv

Abgeschlossene Prototypen und ältere Entwicklungsstände. Die Projekte hier werden nicht mehr weiterentwickelt und dienen nur noch als Referenz. Aktuelle Decoder liegen direkt unter [`hardware/`](../).

**Zählweise der Prototypen:** Die Revisionsbuchstaben schließen an Hardis Original an. Seine Platine 552 gilt als **Rev A**, der erste eigene Prototyp als zweite Ausführung davon als **Rev B**. Die Versionsnummer v2.1 wurde für den Prototyp frei vergeben. Die eigenen SlowThrow-Decoder beginnen unabhängig davon bei v1.0.

## Übersicht

| Ordner | Beschreibung | Rev | Datum |
|---|---|---|---|
| [`TurnoutDecoder`](TurnoutDecoder/) | Erster Prototyp, Layout-Anpassung des ATTiny Mini Stepper | B v2.1 | 2026-12-01 |

---

## TurnoutDecoder – erster Prototyp

Erster eigener Prototyp des Weichendecoders. Er basiert direkt auf dem Eagle-Projekt **ATTiny Mini Stepper** (Platine 552, Ver. 1.0) von Dominik und Hardi aus der [MobaLedLib](https://github.com/Hardi-St/MobaLedLib_Docu/tree/master/Platinen/552_MiniStepper). Das Eagle-Projekt wurde in KiCad importiert; die Schaltung blieb unverändert, überarbeitet wurde das Routing.

![Oberseite](TurnoutDecoder/ATTiny_Mini_Stepper_v2.1_TOP.png)
![Unterseite](TurnoutDecoder/ATTiny_Mini_Stepper_v2.1_BOT.png)

Erster Testaufbau (Dezember 2026): bestückt mit A4988-Modul, NCP1117, DF10S und 33 µF / 35 V, Gleisanschluss rot an B, braun an 0. Das A4988-Modul ist für die ersten Tests nur auf Buchsenleisten gesteckt, nicht eingelötet. In dieser Bauhöhe passt die Platine nicht in die Bettung einer C-Gleis-Weiche.

![Erster Testaufbau](TurnoutDecoder/ATTiny_Mini_Stepper_v2.1_test_setup.jpg)

### Änderungen gegenüber dem Original

- Routing aufgeräumt. Die Leiterbahnführung des Originals war ungewöhnlich, möglicherweise per Autorouter erstellt.

### Merkmale der Platine

- Platinenumriss in Form einer C-Gleis-Weiche, mit Befestigungslöchern
- Anschlüsse für Gleis (`TRACK 0/B`), Motor (`2B 2A 1A 1B`) und LED (`+ −`) als SMD-Lötpads am Rand
- Mikroschritt-Einstellung MS1–MS3 als Lötbrücken auf der Unterseite
- Jumper zum Anlernen der DCC-Adresse (`Teach Adr.`) auf der Unterseite
- Beschriftungsfeld für die DCC-Adresse auf der Unterseite

### Platinendaten

| Parameter | Wert |
|---|---|
| Größe | 68,85 × 26,97 mm |
| Lagen | 2 |
| Dicke | 0,84 mm (laut Board-Setup) |
| Erstellt mit | KiCad 10.0.5 |

### Gleisanschluss

| Pad | Märklin | Kabelfarbe | Netz |
|---|---|---|---|
| B | Bahnstrom, Mittelleiter | rot | DCC-IN1 – über R9 (22 kΩ) als DCC-Signal zum ATtiny (PB2) |
| 0 | Masse, Schienen | braun | DCC-IN2 |

Beide Pads liegen am Brückengleichrichter, die Versorgung funktioniert in beiden Richtungen. Das DCC-Signal wird an B abgegriffen, deshalb rot an B anschließen.

### Motoranschluss

Die Pads entsprechen den Ausgängen des Treibermoduls: 1A/1B = Spule 1, 2A/2B = Spule 2.

| Motor | Pad |
|---|---|
| A+ | 1A |
| A− | 1B |
| B+ | 2A |
| B− | 2B |

Die beiden Anschlüsse einer Spule müssen auf dasselbe Pad-Paar. Vertauschte Spulen oder Polung ändern nur die Drehrichtung; die lässt sich auch beim Anlernen umkehren. Motor nur im stromlosen Zustand an- oder abstecken.

### Programmieranschluss X4

X4 (Footprint `TINA-ISP`, Unterseite) ist ein 2×4-Lötfeld im Raster 2,54 mm mit allen acht Pins des ATtiny85, angeordnet wie bei DIP-8 (gegenüberliegende Pads = gegenüberliegende Pins). Pad 1 ist eckig.

| X4-Pad | ATtiny85-Pin | Netz | ISP |
|---|---|---|---|
| 1 | 1 – PB5 | RESET (`N$2`) | RESET |
| 2 | 8 – VCC | +5V | VCC |
| 3 | 2 – PB3 | DISABLE | – |
| 4 | 7 – PB2 | DCC_SIG | SCK |
| 5 | 3 – PB4 | LED (`N$3`) | – |
| 6 | 6 – PB1 | STEP | MISO |
| 7 | 4 – GND | GND | GND |
| 8 | 5 – PB0 | DIR / PROG | MOSI |

Am aufgebauten Prototyp sitzt auf X4 ein Wannenstecker mit 10-poligem Flachbandkabel (US-Farbcode). Die IDC-Buchse wird verkehrt herum aufgesteckt: Kabel 1 (braun) liegt auf X4-7, Kabel 2 (rot) auf X4-8, Kabel 9/10 sind ohne Kontakt. Die Belegung entspricht nicht dem 10-poligen AVR-ISP-Standard. Farbzuordnung im PDF unten.

RESET hat keinen externen Pull-up, nur den internen des ATtiny. Programmieren und Fehlerbilder: [Firmware-README](../../firmware/README.md#programmieren-über-x4); Adapter auf den 6-poligen ISP-Stecker: [`ATTiny_Mini_Stepper_v2.1_isp_adapter.pdf`](TurnoutDecoder/ATTiny_Mini_Stepper_v2.1_isp_adapter.pdf).

### Programmieradapter (ProgRig)

3D-druckbarer Adapter zum Programmieren ohne Lötverbindung an X4: Die Platine wird in die Aussparung des Oberteils gelegt, Pogo-Pins im Oberteil kontaktieren die Pads von X4. Im Druckteil ist ein 6-poliger Wannenstecker (ISP-6) integriert, an den der AVRISP mkII direkt angeschlossen wird. Auf der gegenüberliegenden Seite kommen zwei Kabel heraus, über die 5 V von einem Netzteil eingespeist werden – der AVRISP mkII versorgt die Platine nicht.

![ProgRig](TurnoutDecoder/ATTiny_Mini_Stepper_ProgRig.png)

Ein schwenkbarer Niederhalter, mit einer Schraube am Oberteil befestigt, drückt die Platine auf die Pogo-Pins, sodass sie beim Programmieren nicht mit den Fingern gehalten werden muss.

Fertiger Aufbau mit eingelegter Platine (noch ohne Schrittmotor-Modul), angeschlossenem AVRISP mkII und 5-V-Einspeisung:

![ProgRig mit eingelegter Platine](TurnoutDecoder/ATTiny_Mini_Stepper_ProgRig_photo.jpg)

| Teil | Datei | Maße (L × B × H) |
|---|---|---|
| Oberteil mit Platinenaufnahme und Pogo-Pins | `ProgRig_Top.stl` | 75,0 × 33,1 × 10,8 mm |
| Bodendeckel | `ProgRig_BottomCover.stl` | 75,0 × 33,1 × 7,0 mm |
| Niederhalter | `Niederhalter_ProgRig.stl` | 44,0 × 12,0 × 10,0 mm |
| Baugruppe | `ATTiny_Mini_Stepper_ProgRig.step` | – |

Pogo-Pins: INGUN GKS-064 305 193 A 0400 L.

Verdrahtung im Adapter laut Schaltplan, Wannenstecker ISP-6 → Pogo-Pin auf X4:

| ISP-6 | Signal | X4-Pad |
|---|---|---|
| 1 | MISO | 6 |
| 2 | VCC | 2 |
| 3 | SCK | 4 |
| 4 | MOSI | 8 |
| 5 | RESET | 1 |
| 6 | GND | 7 |

Die beiden Einspeisekabel liegen an VCC (X4-2) und GND (X4-7). Zum Drucken mit Pins am ATtiny85 und Tabelle für die Durchgangsprüfung: [`ATTiny_Mini_Stepper_ProgRig_pinout.pdf`](TurnoutDecoder/ATTiny_Mini_Stepper_ProgRig_pinout.pdf). Im Muster sind alle Leitungen in einer Farbe verdrahtet; Polarität der Einspeisung daher vor dem Anschließen prüfen.

Druck und Montage:

- Druck in PETG, Standardprofil mit 0,16 mm Schichthöhe. Eine feinere Schicht verbessert die Passgenauigkeit der Platinenaufnahme und der Pogo-Pin-Bohrungen.
- PETG statt PLA, damit das Gehäuse beim Anlöten der Pogo-Pins nicht so schnell weich wird.
- Pogo-Pins nach dem Löten zusätzlich mit Sekundenkleber gesichert.

### Inbetriebnahme des ersten Testaufbaus

Stand Dezember 2026, am DCC-EX-Testaufbau:

| Schritt | Ergebnis |
|---|---|
| Fuses und Sketch mit AVRISP mkII über X4 | erfolgreich, siehe [Firmware-README](../../firmware/README.md#programmieren-über-x4) |
| R1 | ausgelötet, siehe [bekannter Fehler](#bekannter-fehler-led-ausgang-geht-nicht-aus) |
| Mikroschritt | MS1 und MS2 gebrückt, MS3 offen (1/8-Schritt, passend zu `MODE 8`) |
| Vref A4988 | 0,22 V |
| DCC-Adressen | 27 Motor, 28 LED (LED mit Richtung `0` angelernt, Motor _offen_) |
| Motor | fährt hin und her, wird nur leicht warm |
| Endlage | Motor brummt kurz, siehe unten |
| LED | schaltet sauber ein und aus |
| Hub und Endlagen an der Weiche | _offen_ |
| R_sense des A4988-Moduls | _offen_ |

Das kurze Brummen in der Endlage kommt von der Firmware: Ohne Endlagenerkennung fährt sie bei jedem Befehl fest `STEPS_TOTAL` = 1280 Vollschritte, nur mit Anfahr-, ohne Bremsrampe. Ist der mechanische Weg kürzer, läuft der Schlitten an den Anschlag und die restlichen Schritte werden übersprungen. So steht der Schlitten nach jeder Fahrt sicher in der Endlage; auf Dauer belastet das aber Mechanik und Gestänge. `STEPS_TOTAL` lässt sich verringern, bis das Brummen nur noch ganz kurz ist – den Wert erst am eingebauten Antrieb festlegen, da Zungen und Gestänge den Weg verkürzen können. Passender Wert: _offen_. Siehe auch [Stummiforum, Endlagen](../../docs/stummiforum-threads.md#2-endlagen-ungelöst).

### Dateien

| Datei | Inhalt |
|---|---|
| `ATTiny_Mini_Stepper_v2.1.kicad_pro/.kicad_sch/.kicad_pcb` | KiCad-Projekt |
| `ATTiny_Mini_Stepper_v2.1-eagle-import.kicad_sym` | Aus Eagle importierte Symbole |
| `ATTiny_Mini_Stepper_v2.1_schematics.pdf` | Schaltplan als PDF |
| `ATTiny_Mini_Stepper_v2.1_TOP.png` / `_BOT.png` | 3D-Ansicht Ober- und Unterseite |
| `ATTiny_Mini_Stepper_v2.1_test_setup.jpg` | Foto des ersten Testaufbaus |
| `ATTiny_Mini_Stepper_v2.1_isp_adapter.pdf` | Belegung des ISP-Adapters (AVRISP mkII → 10-pol. Kabel → Wannenstecker auf X4), zum Drucken |
| `ATTiny_Mini_Stepper_v2.1.step` | 3D-Modell der bestückten Platine |
| `ATTiny_Mini_Stepper_ProgRig.step` / `.png` | Programmieradapter: Baugruppe und Rendering |
| `ProgRig_Top.stl` / `ProgRig_BottomCover.stl` / `Niederhalter_ProgRig.stl` | Programmieradapter: Druckdateien Oberteil, Bodendeckel und Niederhalter |
| `ATTiny_Mini_Stepper_ProgRig_photo.jpg` | Foto des fertigen Programmieradapters |
| `ATTiny_Mini_Stepper_ProgRig_pinout.pdf` | Programmieradapter: Pinbelegung ISP-6 → X4 → ATtiny85 mit Prüftabelle, zum Drucken |
| `Gerber/` | Fertigungsdaten (Gerber, Bohrdaten, Job-Datei, ZIP für den Fertiger) |
| `ATTiny_Mini_Stepper_Ver100.kicad_pro` | Projektdatei aus dem Eagle-Import (Altlast) |

### Stückliste laut Schaltplan und tatsächliche Bestückung

Der Schaltplan enthält noch die Bauteilwerte aus Hardis Original. Für die Bestückung der Prototypen wurden einige Bauteile durch Typen mit mehr Spannungsreserve oder bessere Verfügbarkeit ersetzt.

| Bauteil | Laut Schaltplan | Gehäuse | Bestückt |
|---|---|---|---|
| IC1 | ATtiny85-20 | SO-8 EIAJ (208 mil) | Microchip ATTINY85-20SU |
| IC2 | A4988-Modul | StepStick | A4988-Modul |
| IC3 | REG1117 (AMS1117-5.0) | SOT-223 | onsemi NCP1117ST50T3G |
| B2 | DB107S | DBS | Vishay DF10S (DFS, Pinbelegung geprüft) |
| Q1 | BS170 | SOT-23 | onsemi 2N7002K |
| C1, C3, C4 | 100 nF | 0805 | Samsung CL21B104KBCNNNC (50 V, X7R) |
| C2 | 47 µF / 25 V | 7343 | AVX TPS 33 µF / 35 V |
| C5 | 10 µF / 16 V | 3528 (Bauform B) | AVX TAJ 10 µF / 16 V, Bauform A (3216) |
| R1 | 1 kΩ | 0805 | nicht bestücken, siehe [bekannter Fehler](#bekannter-fehler-led-ausgang-geht-nicht-aus) |
| R9 | 22 kΩ | 0805 (Eagle-Footprint `M0805`, MELF-Pads) | Chip-Widerstand 0805 passt |

### Hinweise zur Bauteilwahl

- **IC3:** Der originale AMS1117 ist nur bis 15 V Eingangsspannung spezifiziert. Der NCP1117 (20 V) hat bei 18–20 V gleichgerichteter Gleisspannung mehr Reserve. Im Stummiforum wurde von 18 V Gleisspannung berichtet. Die tatsächliche Spannung an der eigenen Anlage messen.
- **C2:** Im Original 47 µF / 25 V. Hier 35 V für mehr Spannungsreserve beim Tantal; 33 µF senken außerdem den Einschaltstrom, wenn viele Decoder am Gleis hängen. Keine 6,3-V-Keramikkondensatoren verwenden – die waren im Forum bei einer Charge unbrauchbar.
- **C5:** Die 1117-Regler brauchen am Ausgang einen Kondensator mit etwas ESR für stabilen Betrieb – Tantal verwenden, keinen Keramik-Kondensator.
- **Q1:** SOT-23-Ersatz für den BS170 (TO-92). Pinbelegung SOT-23: 1 = Gate, 2 = Source, 3 = Drain.

### Bekannter Fehler: LED-Ausgang geht nicht aus

R1 (1 kΩ) liegt auf der Platine zwischen Gate (PB4, Netz N$3) und Drain von Q1 (N$5, LED−). Als Pull-down gehört er zwischen Gate und Source (GND).

Folge: Bei gesperrtem FET fließt der LED-Strom über R1 in den auf low geschalteten Pin PB4. Die LED leuchtet dann nur etwas dunkler als im eingeschalteten Zustand, auch beim Blinken geht sie nicht aus. Am ersten Testaufbau so beobachtet.

Abhilfe:

1. R1 nicht bestücken bzw. auslöten. Das Gate hängt dann direkt an PB4, die LED schaltet sauber.
2. Optional einen Widerstand von 10–100 kΩ zwischen Q1 Pin 1 (Gate) und Pin 2 (Source) nachrüsten, damit die LED während Reset und Programmierung aus bleibt.

Die Platine [SlowThrowDecoder PoC](../SlowThrowDecoder_PoC/) ist davon nicht betroffen, dort liegt der Pull-down (100 kΩ) zwischen Gate und GND.

### Schrittmotor-Treibermodule

| | A4988 | DRV8825 | TMC2208 | TMC2209 |
|---|---|---|---|---|
| Motorspannung | 8–35 V | 8,2–45 V | 4,75–36 V | 4,75–29 V |
| Jumper für 1/8-Schritt (`MODE 8`) | MS1 + MS2 | MS1 + MS2 | keine | keine |
| Strom aus Vref | Vref / (8 · R_sense) | ≈ Vref × 2 | I_rms ≈ Vref × 0,71 | I_rms ≈ Vref × 0,71 |
| Start-Vref (Mini-Stepper) | 0,22 V | ≈ 0,15–0,2 V | ≈ 0,3 V | ≈ 0,3 V |
| Geräusch | hörbar | hörbar | sehr leise | sehr leise |

- Vref immer **vor** dem Anschließen des Motors einstellen.
- Beim A4988 sind je nach Motorcharge 0,22–0,26 V üblich. Fährt der Motor nur in eine Richtung, Vref schrittweise bis ca. 0,29 V erhöhen.
- Motor nie unter Spannung an- oder abstecken.
- Modul nach den Pinnamen (EN, VMOT …) ausrichten, nicht nach der Lage des Potis.
- TMC-Module: Pinbelegung an den Positionen RESET/SLEEP/MS3 (PDN_UART, CLK) im Datenblatt des Herstellers prüfen.

### Lizenz

[GNU LGPL 2.1](../../LICENSE) – abgeleitet vom ATTiny Mini Stepper (Platine 552) aus der [MobaLedLib](https://github.com/Hardi-St/MobaLedLib_Docu), © 2021 Dominik und Hardi Stengelin.

