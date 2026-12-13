<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/logo/slowthrow-logo-dark.svg">
    <img src="docs/logo/slowthrow-logo.svg" alt="SlowThrow" height="64">
  </picture>
</h1>
Langsam stellender Weichenantrieb mit Schrittmotor und DCC-Zubehördecoder für Märklin C-Gleis (H0).

SlowThrow ersetzt den Magnetantrieb einer C-Gleis-Weiche durch einen Mini-Linear-Schrittmotor, der die Weichenzungen langsam und vorbildgerecht umstellt. Jede Weiche bekommt einen eigenen kleinen Decoder, der direkt aus dem Gleis versorgt wird und auf normale DCC-Weichenbefehle reagiert.

> **Status:** In Arbeit – für erste Tests kommt das Schaltungsdesign von Dominik & Hardi zum Einsatz (Rev B v2.1 mit Layout-Anpassung, siehe [Prototyp im Archiv](hardware/archive/)), dazu eigene 3D-gedruckte Motoraufnahmen. Parallel dazu läuft die Entwicklung einer [neuen Decoderplatine](hardware/SlowThrowDecoder_CTrack/) mit fest verbautem Treiber TMC2226; die zugehörige [Testplatine (PoC)](hardware/SlowThrowDecoder_PoC/) ist fertig geroutet und bestellt.

## Funktionen

- Langsames, vorbildgerechtes Umstellen (einstellbare Stellzeit, Beschleunigungsrampe)
- DCC-Zubehördecoder (NMRA), funktioniert mit jeder DCC-Zentrale (Zielsystem: DCC-EX + iTrain)
- Versorgung aus dem Gleis – außer den zwei Gleisanschlüssen keine weitere Verkabelung
- DCC-Adresse per Programmier-Jumper anlernen – keine CV-Programmierung nötig
- Zusätzlicher Ausgang für Weichenlaterne oder Status-LED (eigene oder gemeinsame Adresse)
- Letzte Stellung im EEPROM, unterbrochene Stellvorgänge werden nach dem Einschalten zu Ende gefahren
- Schrittmotor-Treiber: im Prototyp als Steckmodul (A4988, DRV8825, TMC2208 …), auf der neuen Platine fest verbauter TMC2226, per UART vom ATtiny konfiguriert

## Aufbau des Repositorys

| Ordner | Inhalt |
|---|---|
| [`mechanics/`](mechanics/) | 3D-Druck-Aufnahme für den Schrittmotor zum Einbau in C-Gleis-Weichen |
| [`hardware/`](hardware/) | KiCad-Projekte der Decoder-Platinen und gemeinsame Bibliotheken |
| [`hardware/archive/`](hardware/archive/) | Abgeschlossene Prototypen, u. a. der erste Prototyp TurnoutDecoder |
| [`firmware/`](firmware/) | ATtiny-Firmware (Arduino / NmraDcc) |
| [`docs/`](docs/) | Dokumentation, Logos, Datenblätter, Auswertung der Stummiforum-Threads |
| [`tools/`](tools/) | Skripte für KiCad: Export von Schaltplan-PDF und Platinenbildern (`kicad_export/`), Neuaufbau des PoC-Layouts mit Freerouting (`kicad_layout/`) |

## Funktionsprinzip

```mermaid
flowchart TD
    GLEIS["Gleis<br/>(DCC)"]

    subgraph PCB["SlowThrow-Decoder"]
        GR[Brücken-<br/>gleichrichter]
        REG[5-V-Regler<br/>NCP1117]
        MCU[ATtiny<br/>NmraDcc]
        DRV[Schrittmotor-Treiber<br/>TMC2226 / Steckmodul]
        Q1[MOSFET<br/>2N7002K]
    end

    LED[Weichenlaterne /<br/>Status-LED]
    MOT[Linear-<br/>Stepper]
    WEICHE[C-Gleis-<br/>Weiche]

    GLEIS --> GR
    GLEIS -->|DCC-Signal| MCU
    GR -->|V+| REG
    GR -->|V+ Motor| DRV
    REG -->|5 V| MCU
    REG -->|5 V Logik| DRV
    MCU -->|Step / Dir / Enable<br/>UART| DRV
    MCU -->|LED| Q1
    Q1 --> LED
    DRV --> MOT
    MOT -->|Federdraht| WEICHE

    style PCB fill:none,stroke-dasharray: 6 4
```

## Einbauraum

Um den exakt zur Verfügung stehenden Bauraum im Bett einer C-Gleis-Weiche zu bestimmen, habe ich verschiedene Templates gedruckt. Hier ein Beispiel passend für die linke Weiche 24611, mit eingezeichnetem Stellhebel:

![Template für den freien Einbauraum in der linken C-Gleis-Weiche 24611](mechanics/cad/TemplateFreeSpace_CTrack_24611.png)

CAD-Daten: [`mechanics/cad/TemplateFreeSpace_CTrack_24611.step`](mechanics/cad/TemplateFreeSpace_CTrack_24611.step)

## Entwicklungsstand

| Stand | Beschreibung |
|---|---|
| [TurnoutDecoder (Rev B v2.1)](hardware/archive/) | Erster Prototyp: Hardis Eagle-Projekt in KiCad importiert, Schaltung unverändert, Layout an die Form der C-Gleis-Weiche angepasst |
| [SlowThrowDecoder_PoC (v1.0)](hardware/SlowThrowDecoder_PoC/) | Testplatine mit ATtiny und TMC2226, noch ohne Weichenform: DCC-Empfang, UART-Konfiguration, StealthChop und StallGuard testen. Layout fertig, Platine bestellt |
| [SlowThrowDecoder_CTrack](hardware/SlowThrowDecoder_CTrack/) | Weiterentwicklung als eigener SlowThrow-Decoder in der Form der C-Gleis-Weiche, in Entwicklung |

Warum der Umweg über den Prototyp: Der Einstieg erfolgt bewusst mit erprobter Hardware – Hardis Schaltung, die im Stummiforum bereits nachgebaut wurde. Damit fällt die eigene Platine als Fehlerquelle weitgehend weg, und es lässt sich gefahrlos mit der Firmware experimentieren: DCC-Empfang, Anlernen, Ansteuerung des Motors. Die Erkenntnisse fließen in die eigenen Platinen ein.

Erster Testaufbau des Prototyps [TurnoutDecoder Rev B v2.1](hardware/archive/). Das A4988-Modul ist für die ersten Tests nur auf Buchsenleisten gesteckt, nicht eingelötet. In dieser Bauhöhe passt die Platine nicht in die Bettung einer C-Gleis-Weiche.

![Erster Testaufbau des Prototyps TurnoutDecoder Rev B v2.1](hardware/archive/TurnoutDecoder/ATTiny_Mini_Stepper_v2.1_test_setup.jpg)

Zum Programmieren des Prototyps gibt es den 3D-gedruckten Adapter [ProgRig](hardware/archive/#programmieradapter-progrig): Die Platine wird eingelegt, Pogo-Pins kontaktieren den Programmieranschluss X4, der AVRISP mkII wird direkt am integrierten Wannenstecker angeschlossen, 5 V kommen von einem Netzteil.

![Programmieradapter ProgRig für den Prototyp](hardware/archive/TurnoutDecoder/ATTiny_Mini_Stepper_ProgRig.png)

Fertiger Aufbau mit eingelegter Platine (noch ohne Schrittmotor-Modul). Ein schwenkbarer Niederhalter drückt die Platine auf die Pogo-Pins:

![Programmieradapter ProgRig mit eingelegter Platine](hardware/archive/TurnoutDecoder/ATTiny_Mini_Stepper_ProgRig_photo.jpg)

Für die neuen Platinen (PoC, C-Gleis-Decoder) muss ein eigener Adapter konstruiert werden, passend zu Umriss und Programmieranschluss der jeweiligen Platine: _offen_.

Testplatine SlowThrowDecoder_PoC v1.0 (3D-Ansicht aus KiCad):

| Oberseite | Unterseite |
|---|---|
| ![Testplatine PoC, Oberseite](hardware/SlowThrowDecoder_PoC/SlowThrowDecoder_PoC_rendering_top.png) | ![Testplatine PoC, Unterseite](hardware/SlowThrowDecoder_PoC/SlowThrowDecoder_PoC_rendering_bottom.png) |

## Danksagung

Der Decoder basiert auf dem **ATTiny Mini Stepper** (Platine 552) von Dominik und Hardi Stengelin aus dem Projekt [MobaLedLib](https://github.com/Hardi-St/MobaLedLib_Docu). Vielen Dank für die Veröffentlichung von Schaltplan, Layout und Firmware.

Über die beiden Stummiforum-Threads (siehe [Links](#links)) bin ich 2024 auf das Projekt aufmerksam geworden. Eine Auswertung der Threads mit den Erkenntnissen für SlowThrow steht in [`docs/stummiforum-threads.md`](docs/stummiforum-threads.md).

## Lizenz

| Teil | Lizenz | Datei |
|---|---|---|
| Firmware (`firmware/`) | GNU LGPL 2.1 | [`LICENSE`](LICENSE) |
| Hardware (`hardware/`) | GNU LGPL 2.1 | [`LICENSE`](LICENSE) |
| Mechanik (`mechanics/`) | CC BY-SA 4.0 | [`mechanics/LICENSE`](mechanics/LICENSE) |

Firmware und Platine sind von Hardis ATTiny Mini Stepper abgeleitet, der im Repository [MobaLedLib_Docu](https://github.com/Hardi-St/MobaLedLib_Docu) unter der LGPL 2.1 veröffentlicht ist. Deshalb stehen auch die abgeleiteten Teile unter dieser Lizenz. Die Mechanik ist eine eigene Entwicklung und steht unter Creative Commons BY-SA 4.0.

## Links

- Stummiforum: [Langsamer Weichenantrieb für C-Gleis mit Schrittmotor und DCC Steuerung](https://www.stummiforum.de/t213531f7-Langsamer-Weichenantrieb-fuer-C-Gleis-mit-Schrittmotor-und-DCC-Steuerung.html)
- Stummiforum: [ATTiny_Mini_Stepper Platine für MäTrix C-Weichen](https://www.stummiforum.de/t195683f7-ATTiny-Mini-Stepper-Platine-fuer-MaeTrix-C-Weichen.html)

