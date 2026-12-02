# Auswertung der Stummiforum-Threads

Zusammenfassung der beiden Stummiforum-Threads zum ATTiny Mini Stepper von Dominik und Hardi und was daraus für SlowThrow folgt. Über diese Threads bin ich 2024 auf das Projekt aufmerksam geworden.

> Stand der Auswertung: 2026-12-02. Gelesen wurden alle Seiten beider Threads. Dateianhänge waren ohne Anmeldung nur als Dateiname sichtbar, ihr Inhalt wurde nicht geprüft.

## Die Threads

| Thread | Gestartet | Letzter Beitrag | Umfang |
|---|---|---|---|
| [ATTiny_Mini_Stepper Platine für MäTrix C-Weichen](https://www.stummiforum.de/t195683f7-ATTiny-Mini-Stepper-Platine-fuer-MaeTrix-C-Weichen.html) | fbstr (Frank), 25.08.2021 | 20.05.2026 | 67 Beiträge, 3 Seiten |
| [Langsamer Weichenantrieb für C-Gleis mit Schrittmotor und DCC Steuerung](https://www.stummiforum.de/t213531f7-Langsamer-Weichenantrieb-fuer-C-Gleis-mit-Schrittmotor-und-DCC-Steuerung.html) | Hardi, 22.03.2023 | 28.06.2026 | 30 Beiträge, 2 Seiten |

- **ATTiny_Mini_Stepper Platine für MäTrix C-Weichen** ist der Bau-Thread: Bestückung, Programmierung, Fehlersuche und Erfahrungen der Nachbauer.
- **Langsamer Weichenantrieb für C-Gleis …** stellt das Gesamtkonzept vor: Platine (ca. 4,5 mm dick, passt in jede C-Weiche), 3D-gedruckter Motorhalter von Dominik, Stellstange aus gebogenem Draht, Versorgung aus dem Gleis, zweite DCC-Adresse für die Laterne, Stellzeit per Software (vorbildgerecht 3 s).

Beide Threads sind noch aktiv, die Entwicklung steht aber seit 2021 weitgehend still. Es gibt einige Nachbauer, die Erkenntnisse liegen verstreut in einzelnen Beiträgen. Eine gepflegte Version der Platine gibt es nicht; Dateien hängen als ZIP- und STL-Dateien an verschiedenen Beiträgen, die Quelldaten liegen im Repository [MobaLedLib_Docu](https://github.com/Hardi-St/MobaLedLib_Docu).

## Erkenntnisse für SlowThrow

### 1. Die Motoren sind der Schwachpunkt

- Hardi hatte bei einer Charge von 12 Antrieben 52 % Ausschuss: verbogene Gehäuse, abgebrochene Kontakte, schwergängige Antriebe. Eine neue Charge lief bisher ohne Ausfall.
- fbstr hat 13 Antriebe im Einsatz, ohne Ausfall im Betrieb; er schätzt, dass etwa jeder zehnte Motor schon neu defekt ist.
- Als schwierigster Schritt beim Aufbau gilt das Anlöten der Motordrähte.
- Zur langfristigen Verfügbarkeit der Motoren rät Hardi, gleich doppelt so viele zu kaufen.

**Folgerung:** Motoren vor dem Einbau einzeln prüfen, Ersatz einplanen, Anschlussdrähte in der Motoraufnahme zugentlasten.

### 2. Die Endlagen sind ungelöst

Der Motor fährt nach dem mechanischen Anschlag weiter und bleibt manchmal hängen; zusätzlich wurden die Mikroschritt-Jumper vom Treiber nicht sauber gelesen (Siki, 12/2024).

**Folgerung:** Endlagenerkennung vorsehen – Hall-Sensor am Schlitten, DIAG-Ausgang des Treibers oder beim TMC2209 die Lasterkennung StallGuard. Das spricht für den ATtiny1614 mit mehr freien Pins.

### 3. Vref ist heikel

- Üblich sind 220–260 mV, je nach Charge der Motoren.
- Bei einem Nachbauer fuhr der Motor nur in eine Richtung; erst mit 285 mV lief er zuverlässig.

**Folgerung:** Mit dem Startwert beginnen und bei Problemen schrittweise bis ca. 0,29 V erhöhen.

### 4. Maße und Mechanik

- Unter dem C-Gleis sind etwa **6 mm** Höhe frei.
- Für den vollen Hub wurde der Mitnehmer um ca. **1,5 mm** gekürzt.
- Federstahldraht 0,5 mm war unter Last zu schwergängig (MJBB); andere verwenden 0,5-mm-Messingdraht. Hardi empfiehlt Federstahl mit Öse.
- Die Befestigungslöcher der Platine wurden auf 1,7 mm aufgebohrt, damit sie auf die Bolzen im Weichenbett passen.
- Bei der Linksweiche musste etwas Kunststoff weggefräst werden.
- Das Gestänge muss leichtgängig sein; bei der DKW war die Bewegung „etwas wackelig“.

### 5. Bauteilwahl

- 6,3-V-Keramikkondensatoren aus einer Charge waren unbrauchbar; empfohlen wurden 100 µF / 35 V bzw. 2 × 47 µF / 35 V. Der 35-V-Tantal in SlowThrow geht in die gleiche Richtung.
- Ein Nachbauer brauchte für den Märklin-Magnetantrieb 18 V statt 15 V Gleisspannung. Der NCP1117 (bis 20 V) hat hier mehr Reserve als der AMS1117 (bis 15 V).
- Am DCC-Eingang (22 kΩ an PB2) reichen laut Hardi die internen Schutzdioden.

### 6. PROG-Pins lösen versehentlich aus

Schon eine Berührung mit dem Finger kann den Programmiermodus auslösen; als Abhilfe wurde Tesafilm über den Pins genannt.

**Folgerung:** PROG auf der neuen Platine schwer erreichbar platzieren und in der Firmware nur einen eindeutigen Tastendruck auswerten.

### 7. Reihenfolge beim Programmieren

Die ersten Testplatinen liefen nicht, weil der Bootloader nach dem Sketch gebrannt wurde – „Bootloader brennen“ überschreibt den Sketch.

**Folgerung:** Erst Bootloader (Fuses), dann Sketch. Mit UPDI auf dem ATtiny1614 gibt es keine Takt-Fuses und keinen Bootloader mehr.

### 8. Dreiwegweiche und DKW

- Bei der schlanken DKW reicht der Ausschnitt für die Stellstange nicht.
- Bei Dreiwegweichen gab es Kurzschlüsse mit Märklin-Loks und Kontaktprobleme; Hardi rät, sie nur in der Ebene zu verbauen.
- Die Idee, den Mittelleiter per Solid-State-Relais umzupolen, verwirft Hardi: der dafür nötige Pin ist der Reset-Pin, dann braucht man einen High-Voltage-Programmer.

**Folgerung:** Diese Varianten erst nach der Standardweiche angehen.

## Einschätzung

Das Konzept funktioniert – laut Hardi mit „deutlich mehr Kraft als der Märklin Antrieb“. Es fehlen bisher Messwerte (Hub, Kraft, Stromaufnahme), Dauertests, eine saubere Endlagenerkennung und eine zusammenhängende Dokumentation. Genau dort setzt SlowThrow an. Sobald die neue Platine läuft, lohnt sich ein Beitrag in Hardis Thread.
