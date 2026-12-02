# SlowThrow
 
Langsam stellender Weichenantrieb mit Schrittmotor und DCC-Zubehördecoder für Märklin C-Gleis (H0).
 
SlowThrow ersetzt den Magnetantrieb einer C-Gleis-Weiche durch einen Mini-Linear-Schrittmotor, der die Weichenzungen langsam und vorbildgerecht umstellt. Jede Weiche bekommt einen eigenen kleinen Decoder, der direkt aus dem Gleis versorgt wird und auf normale DCC-Weichenbefehle reagiert.
 
> **Status:** In Arbeit – erste Prototyp-Platinen (Rev A) bestellt, Mechanik in Konstruktion.
 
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
| [`firmware/`](firmware/) | ATtiny85-Firmware (Arduino / NmraDcc) |
| [`docs/`](docs/) | Dokumentation, Inbetriebnahme, Bilder |
 
## Funktionsprinzip
 
```mermaid
flowchart TD
    GLEIS["Gleis<br/>(DCC)"] --> GR[Brücken-<br/>gleichrichter]
    GR -->|V+| REG[5-V-Regler<br/>NCP1117]
    GR -->|V+ Motor| DRV
    GLEIS -->|DCC-Signal| MCU
    REG -->|5 V| MCU[ATtiny85<br/>NmraDcc]
    REG -->|5 V Logik| DRV
    MCU -->|Step / Dir / Enable| DRV[Treibermodul<br/>A4988 / TMC2208]
    MCU -->|LED| Q1[MOSFET<br/>2N7002K]
    Q1 --> LED[Weichenlaterne /<br/>Status-LED]
    DRV --> MOT[Linear-<br/>Stepper]
    MOT -->|Federdraht| WEICHE[C-Gleis-<br/>Weiche]
```
 
## Danksagung
 
Der Decoder basiert auf dem **ATTiny Mini Stepper** (Platine 552) von Hardi Stengelin und Dominik aus dem Projekt [MobaLedLib](https://github.com/Hardi-St/MobaLedLib_Docu). Vielen Dank für die Veröffentlichung von Schaltplan, Layout und Firmware.
 
## Lizenz
 
| Teil | Lizenz | Datei |
|---|---|---|
| Firmware (`firmware/`) | GNU LGPL 2.1 | [`LICENSE`](LICENSE) |
| Hardware (`hardware/`) | GNU LGPL 2.1 | [`LICENSE`](LICENSE) |
| Mechanik (`mechanics/`) | CC BY-SA 4.0 | [`mechanics/LICENSE`](mechanics/LICENSE) |
 
Firmware und Platine sind von Hardis ATTiny Mini Stepper abgeleitet, der im Repository [MobaLedLib_Docu](https://github.com/Hardi-St/MobaLedLib_Docu) unter der LGPL 2.1 veröffentlicht ist. Deshalb stehen auch die abgeleiteten Teile unter dieser Lizenz. Die Mechanik ist eine eigene Entwicklung und steht unter Creative Commons BY-SA 4.0.
 
## Links
 
- Baubericht: [100prznt.de](https://100prznt.de)
 
