"""Erzeugt rca_Controller/ATtiny1614-SS und rca_Power/TMC2226-SA (KiCad-10-Symbolformat).

Aufruf: python3 gen_symbols.py <Ausgabeordner>
Schreibt rca_Controller.kicad_sym und rca_Power.kicad_sym mit je nur diesem einen Symbol in den
Ausgabeordner. Nicht direkt nach Rca.KiCadLibs schreiben, sonst gehen weitere Symbole der
Bibliotheken verloren; danach mit `kicad-cli sym upgrade --force` normalisieren und übernehmen.
"""
import sys
F = '(effects (font (size 1.27 1.27)))'
FH = '(effects (font (size 1.27 1.27)) (hide yes))'

def prop(name, val, x, y, hide=False, just=''):
    eff = FH if hide else (f'(effects (font (size 1.27 1.27)) (justify {just}))' if just else F)
    return f'(property "{name}" "{val}" (at {x} {y} 0) {eff})'

def pin(typ, x, y, ang, name, num, hide=False, length=2.54):
    h = ' (hide yes)' if hide else ''
    return (f'(pin {typ} line (at {x} {y} {ang}) (length {length}){h} '
            f'(name "{name}" {F}) (number "{num}" {F}))')

def symbol(name, ref, x0, y0, x1, y1, props, pins):
    body = f'(rectangle (start {x0} {y0}) (end {x1} {y1}) (stroke (width 0.254) (type default)) (fill (type background)))'
    return (f'(symbol "{name}" (pin_names (offset 1.016)) (exclude_from_sim no) (in_bom yes) (on_board yes) '
            + ' '.join(props)
            + f' (symbol "{name}_0_1" {body}) (symbol "{name}_1_1" ' + ' '.join(pins) + ') (embedded_fonts no))')

def lib(*syms):
    return '(kicad_symbol_lib (version 20251024) (generator "kicad_symbol_editor") (generator_version "10.0") ' + ' '.join(syms) + ')\n'

# ---------- ATtiny1614-SS (SOIC-14) ----------
L, R = -17.78, 17.78
t_pins = [
    pin('power_in', 0, 15.24, 270, 'VCC', 1),
    pin('power_in', 0, -15.24, 90, 'GND', 14),
    pin('bidirectional', L, 10.16, 0, 'PA0/UPDI', 10),
    pin('bidirectional', L, 7.62, 0, 'PA1/MOSI', 11),
    pin('bidirectional', L, 5.08, 0, 'PA2/MISO', 12),
    pin('bidirectional', L, 2.54, 0, 'PA3/SCK', 13),
    pin('bidirectional', L, 0, 0, 'PA4/~{SS}', 2),
    pin('bidirectional', L, -2.54, 0, 'PA5', 3),
    pin('bidirectional', L, -5.08, 0, 'PA6/DAC', 4),
    pin('bidirectional', L, -7.62, 0, 'PA7', 5),
    pin('bidirectional', R, 10.16, 180, 'PB0/SCL', 9),
    pin('bidirectional', R, 7.62, 180, 'PB1/SDA', 8),
    pin('bidirectional', R, 5.08, 180, 'PB2/TXD', 7),
    pin('bidirectional', R, 2.54, 180, 'PB3/RXD', 6),
]
attiny = symbol('ATtiny1614-SS', 'U', -15.24, 12.7, 15.24, -12.7, [
    prop('Reference', 'U', -15.24, 13.97, just='left bottom'),
    prop('Value', 'ATtiny1614-SS', 1.27, 13.97, just='left bottom'),
    prop('Footprint', 'Package_SO:SOIC-14_3.9x8.7mm_P1.27mm', 0, 0, True),
    prop('Datasheet', 'https://www.microchip.com/en-us/product/ATtiny1614', 0, 0, True),
    prop('Description', 'tinyAVR 1-series, 20 MHz, 16 kB Flash, 2 kB SRAM, 256 B EEPROM, UPDI, SOIC-14', 0, 0, True),
    prop('ki_keywords', 'AVR tinyAVR ATtiny1614 UPDI', 0, 0, True),
    prop('ki_fp_filters', 'SOIC*3.9x8.7mm*P1.27mm*', 0, 0, True),
], t_pins)

# ---------- TMC2226-SA (HTSSOP-28 mit EP) ----------
L, R = -15.24, 15.24
m_pins = [
    pin('power_in', -5.08, 33.02, 270, 'VCC_IO', 19),
    pin('power_out', 0, 33.02, 270, '5VOUT', 11),
    pin('power_in', 5.08, 33.02, 270, 'VS', 3),
    pin('power_in', 7.62, 33.02, 270, 'VS', 26),
    pin('power_in', 0, -30.48, 90, 'GND', 6),
    pin('passive', 0, -30.48, 90, 'GND', 22, hide=True),
    pin('passive', 0, -30.48, 90, 'GND', 29, hide=True),
    pin('passive', 5.08, -30.48, 90, 'NC', 13),
    pin('input', L, 17.78, 0, 'STEP', 20),
    pin('input', L, 15.24, 0, 'DIR', 23),
    pin('input', L, 12.7, 0, '~{EN}', 5),
    pin('bidirectional', L, 7.62, 0, 'PDN_UART', 18),
    pin('input', L, 2.54, 0, 'MS1_AD0', 12),
    pin('input', L, 0, 0, 'MS2_AD1', 14),
    pin('input', L, -5.08, 0, 'SPREAD', 10),
    pin('input', L, -7.62, 0, 'STDBY', 24),
    pin('input', L, -10.16, 0, 'CLK', 17),
    pin('input', L, -15.24, 0, 'VREF', 21),
    pin('output', L, -20.32, 0, 'DIAG', 15),
    pin('output', L, -22.86, 0, 'INDEX', 16),
    pin('passive', R, 17.78, 180, 'VCP', 9),
    pin('passive', R, 15.24, 180, 'CPO', 7),
    pin('passive', R, 12.7, 180, 'CPI', 8),
    pin('output', R, 5.08, 180, 'OA1', 28),
    pin('output', R, 2.54, 180, 'OA2', 25),
    pin('output', R, -2.54, 180, 'OB1', 1),
    pin('output', R, -5.08, 180, 'OB2', 4),
    pin('passive', R, -15.24, 180, 'BRA', 27),
    pin('passive', R, -17.78, 180, 'BRB', 2),
]
tmc = symbol('TMC2226-SA', 'U', -12.7, 30.48, 12.7, -27.94, [
    prop('Reference', 'U', -12.7, 31.75, just='left bottom'),
    prop('Value', 'TMC2226-SA', 8.89, 31.75, just='left bottom'),
    prop('Footprint', 'Package_SO:HTSSOP-28-1EP_4.4x9.7mm_P0.65mm_EP2.75x6.2mm_ThermalVias', 0, 0, True),
    prop('Datasheet', 'https://www.analog.com/en/products/tmc2226.html', 0, 0, True),
    prop('Description', 'Schrittmotor-Treiber 2 A, 4,75–29 V, UART, StealthChop2, StallGuard4, HTSSOP-28 mit Exposed Pad (Pin 29 = GND)', 0, 0, True),
    prop('ki_keywords', 'stepper driver Trinamic TMC2226 UART', 0, 0, True),
    prop('ki_fp_filters', 'HTSSOP*1EP*4.4x9.7mm*P0.65mm*', 0, 0, True),
], m_pins)

out = sys.argv[1]
open(f'{out}/rca_Controller.kicad_sym', 'w').write(lib(attiny))
open(f'{out}/rca_Power.kicad_sym', 'w').write(lib(tmc))
