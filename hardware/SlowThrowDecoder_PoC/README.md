<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/slowthrow-logo-dark.svg">
  <img src="../../docs/logo/slowthrow-logo.svg" alt="SlowThrow" height="64">
</picture>

# PoC - ATtiny1614 mit TMC2226

Testplatine (Proof of Concept) für den CTrack-Decoder v1.0 mit ATtiny1614 und TMC2226. Ziele, Stückliste und Hinweise stehen in [`../SlowThrowDecoder_CTrack/PoC.md`](../SlowThrowDecoder_CTrack/PoC.md).

Schaltplan als PDF: [`SlowThrowDecoder_PoC_v1.0_schematics.pdf`](SlowThrowDecoder_PoC_v1.0_schematics.pdf)

## Stand

| Version | Inhalt |
|---|---|
| v1.0 | Schaltplan, ERC ohne Fehler; Platine noch leer |

## Projekt

- KiCad 10, angelegt aus der Vorlage `RCA_Projektvorlage` (Rca.KiCadTemplates), Zeichnungsrahmen im Projekt eingebettet.
- Symbole ATtiny1614 (`rca_Controller:ATtiny1614-SS`) und TMC2226 (`rca_Power:TMC2226-SA`) aus [Rca.KiCadLibs](https://github.com/100prznt/Rca.KiCadLibs), eingebunden über `${RCA_LIB}`.
- Alle übrigen Symbole sowie alle Footprints aus den KiCad-Standardbibliotheken.

## Schaltungsblöcke

| Block | Bauteile | Hinweis |
|---|---|---|
| Versorgung | J1, D1 DF10S, D2 SMBJ18A, C1–C3, U1 NCP1117-5.0 | VS ungeregelt hinter dem Gleichrichter, +5V für ATtiny und VCC_IO |
| DCC-Eingang | R1 22 kΩ, R2 47 kΩ, JP1 | Jumper wählt den Vorwiderstand zu PA7 |
| Mikrocontroller | U2 ATtiny1614, C4 | Pinbelegung siehe [CTrack-README](../SlowThrowDecoder_CTrack/README.md) |
| TMC2226 | U3, C5–C10, R7/R8 Sense, R9/R10 VREF, R5 UART, R6 ENN | MS1/MS2 = GND → UART-Adresse 0 |
| LED, Taster | Q1 2N7002K, R3, J2, SW1 | LED-Anode an +5V, Vorwiderstand an der LED |
| Anschlüsse | J3 UPDI, J4 EXT (PA1/PA2), J5 DEBUG (PDN_UART), J6 Motor | |

## Offene Punkte

- TVS-Diode: Wert nach Messung der Gleisspannung prüfen.
- D1: Footprint Vishay DFS – gegen das bestellte Bauteil prüfen.
- VREF-Teiler R9/R10 oder interne Referenz (GCONF.I_scale_analog) – _offen_.
- UPDI-Serienwiderstand 470 Ω – Empfehlung von megaTinyCore prüfen.
- Platinenlayout.
