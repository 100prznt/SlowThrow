<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/logo/slowthrow-logo-dark.svg">
    <img src="docs/logo/slowthrow-logo.svg" alt="SlowThrow" height="64">
  </picture>
</h1>
Langsam stellender Weichenantrieb mit Schrittmotor und DCC-Zubehördecoder für Märklin C-Gleis (H0).
 
SlowThrow ersetzt den Magnetantrieb einer C-Gleis-Weiche durch einen Mini-Linear-Schrittmotor, der die Weichenzungen langsam und vorbildgerecht umstellt. Jede Weiche bekommt einen eigenen kleinen Decoder, der direkt aus dem Gleis versorgt wird und auf normale DCC-Weichenbefehle reagiert.
 
> **Status:** In Arbeit – für erste Tests kommt das Schaltungsdesign von Dominik & Hardi zum Einsatz (Rev B v2.1 mit Layout-Anpassung, siehe [Prototyp im Archiv](hardware/archiv/)), dazu eigene 3D-gedruckte Motoraufnahmen. Parallel dazu läuft die Entwicklung einer [neuen Decoderplatine](hardware/SlowThrowDecoder_CTrack/).
 
## Funktionen
 
- Langsames, vorbildgerechtes Umstellen (einstellbare Stellzeit, Beschleunigungsrampe)
- DCC-Zubehördecoder (NMRA), funktioniert mit jeder DCC-Zentrale (Zielsystem: DCC-EX + iTrain)
- Versorgung aus dem Gleis – außer den zwei Gleisanschlüssen keine weitere Verkabelung
- DCC-Adresse per Programmier-Jumper anlernen – keine CV-Programmierung nötig
- Zusätzlicher Ausgang für Weichenlaterne oder Status-LED (eigene oder gemeinsame Adresse)
- Letzte Stellung im EEPROM, unterbrochene Stellvorgänge werden nach dem Einschalten zu Ende gefahren
- Steckbares Schrittmotor-Treibermodul (A4988, DRV8825, TMC2208 …)
## Aufbau des Repositorys
 
| Ordner | Inhalt |
|---|---|
| [`mechanics/`](mechanics/) | 3D-Druck-Aufnahme für den Schrittmotor zum Einbau in C-Gleis-Weichen |
| [`hardware/`](hardware/) | KiCad-Projekte der Decoder-Platinen und gemeinsame Bibliotheken |
| [`hardware/archiv/`](hardware/archiv/) | Abgeschlossene Prototypen, u. a. der erste WeichenDecoder |
| [`firmware/`](firmware/) | ATtiny-Firmware (Arduino / NmraDcc) |
| [`docs/`](docs/) | Dokumentation, Inbetriebnahme, Bilder |
 
## Funktionsprinzip
 
```mermaid
flowchart TD
    GLEIS["Gleis<br/>(DCC)"]
 
    subgraph PCB["SlowThrow-Decoder"]
        GR[Brücken-<br/>gleichrichter]
        REG[5-V-Regler<br/>NCP1117]
        MCU[ATtiny<br/>NmraDcc]
        DRV[Treibermodul<br/>A4988 / TMC2208]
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
    MCU -->|Step / Dir / Enable| DRV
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
| [WeichenDecoder (Rev B v2.1)](hardware/archiv/) | Erster Prototyp: Hardis Eagle-Projekt in KiCad importiert, Schaltung unverändert, Layout an die Form der C-Gleis-Weiche angepasst |
| [SlowThrowDecoder_CTrack](hardware/SlowThrowDecoder_CTrack/) | Weiterentwicklung als eigener SlowThrow-Decoder |
 
## Danksagung
 
Der Decoder basiert auf dem **ATTiny Mini Stepper** (Platine 552) von Hardi Stengelin und Dominik aus dem Projekt [MobaLedLib](https://github.com/Hardi-St/MobaLedLib_Docu). Vielen Dank für die Veröffentlichung von Schaltplan, Layout und Firmware.
 
Über die beiden Stummiforum-Threads (siehe [Links](#links)) bin ich 2024 auf das Projekt aufmerksam geworden. Eine Auswertung der Threads mit den Erkenntnissen für SlowThrow steht in [`docs/stummiforum-threads.md`](docs/stummiforum-threads.md).
 
## Lizenz
 
| Teil | Lizenz | Datei |
|---|---|---|
| Firmware (`firmware/`) | GNU LGPL 2.1 | [`LICENSE`](LICENSE) |
| Hardware (`hardware/`) | GNU LGPL 2.1 | [`LICENSE`](LICENSE) |
| Mechanik (`mechanics/`) | CC BY-SA 4.0 | [`mechanics/LICENSE`](mechanics/LICENSE) |
 
Firmware und Platine sind von Hardis ATTiny Mini Stepper abgeleitet, der im Repository [MobaLedLib_Docu](https://github.com/Hardi-St/MobaLedLib_Docu) unter der LGPL 2.1 veröffentlicht ist. Deshalb stehen auch die abgeleiteten Teile unter dieser Lizenz. Die Mechanik ist eine eigene Entwicklung und steht unter Creative Commons BY-SA 4.0.
 
## Links
 
- Baubericht: [100prznt.de](https://100prznt.de)
- Stummiforum: [Langsamer Weichenantrieb für C-Gleis mit Schrittmotor und DCC Steuerung](https://www.stummiforum.de/t213531f7-Langsamer-Weichenantrieb-fuer-C-Gleis-mit-Schrittmotor-und-DCC-Steuerung.html)
- Stummiforum: [ATTiny_Mini_Stepper Platine für MäTrix C-Weichen](https://www.stummiforum.de/t195683f7-ATTiny-Mini-Stepper-Platine-fuer-MaeTrix-C-Weichen.html)
 
