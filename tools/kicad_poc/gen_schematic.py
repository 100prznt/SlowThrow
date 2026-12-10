# Erzeugt den Schaltplan der PoC-Testplatine (SlowThrowDecoder_PoC) aus der RCA-Projektvorlage.
# Verbindungen über kurze Leitungsstummel mit Netzlabels bzw. Power-Symbolen an jedem Pin.
import sys, os, uuid, copy, re
sys.path.insert(0, os.path.dirname(__file__))
from sexp import *
from libs import flat, pins

TEMPLATE = sys.argv[1]   # Vorlage .kicad_sch
OUT = sys.argv[2]
PROJECT = 'SlowThrowDecoder_PoC'

def U(): return str(uuid.uuid4())
S = Sym
ROOT = U()
items = []          # Schaltplan-Elemente
lib_ids = set()
power_count = [0]
expect = {}         # erwartete Netze: (ref, pin) -> net

POWER = {'GND': 'power:GND', '+5V': 'power:+5V', 'VS': 'power:VS'}
STUB = 2.54

def r(v): return round(v, 4)

def place_symbol(ref, lib_id, value, x, y, footprint=None, rot=0, extra=None, hide_ref=False, mirror=None):
    lib_ids.add(lib_id)
    sym = flat(lib_id)
    inst = [S('symbol'), [S('lib_id'), lib_id], [S('at'), x, y, rot], [S('unit'), 1], [S('body_style'), 1],
            [S('exclude_from_sim'), S('no')], [S('in_bom'), S('no') if ref.startswith('#') else S('yes')],
            [S('on_board'), S('no') if ref.startswith('#') else S('yes')], [S('in_pos_files'), S('yes')],
            [S('dnp'), S('no')], [S('uuid'), U()]]
    for p in find(sym, 'property'):
        name = p[1]
        if name.startswith('ki_'): continue
        q = copy.deepcopy(p)
        if name == 'Reference': q[2] = ref
        if name == 'Value': q[2] = value
        if name == 'Footprint' and footprint is not None: q[2] = footprint
        at = first(q, 'at')
        px, py = float(at[1]), float(at[2])
        ang = float(at[3]) if len(at) > 3 else 0
        if rot in (90, 270):
            # Felder bei gedrehten Symbolen einfach neben das Symbol legen
            px, py = (py, -px) if rot == 90 else (-py, px)
        at[1], at[2] = r(x + px), r(y - py)
        if len(at) > 3: at[3] = ang
        if name == 'Reference' and hide_ref and not first(q, 'hide'):
            q.insert(3, [S('hide'), S('yes')])
        inst.append(q)
    if extra:
        for k, v in extra.items():
            inst.append([S('property'), k, v, [S('at'), x, y, 0], [S('hide'), S('yes')], [S('show_name'), S('no')],
                         [S('do_not_autoplace'), S('no')], [S('effects'), [S('font'), [S('size'), 1.27, 1.27]]]])
    for no in sorted({p[0] for p in pins(lib_id)}, key=lambda s: (len(s), s)):
        inst.append([S('pin'), no, [S('uuid'), U()]])
    inst.append([S('instances'), [S('project'), PROJECT, [S('path'), '/' + ROOT, [S('reference'), ref], [S('unit'), 1]]]])
    items.append(inst)
    return sym

def wire(x1, y1, x2, y2):
    items.append([S('wire'), [S('pts'), [S('xy'), r(x1), r(y1)], [S('xy'), r(x2), r(y2)]],
                  [S('stroke'), [S('width'), 0], [S('type'), S('default')]], [S('uuid'), U()]])

def power(net, x, y, d):
    """Power-Symbol am Punkt (x,y), Grafik zeigt in Richtung d."""
    power_count[0] += 1
    if net == 'GND': rot = {'down': 0, 'right': 90, 'up': 180, 'left': 270}[d]
    else: rot = {'up': 0, 'left': 90, 'down': 180, 'right': 270}[d]
    place_symbol('#PWR%02d' % power_count[0], POWER[net], net, x, y, rot=rot, hide_ref=True)

def label(net, x, y, d):
    ang = {'right': 0, 'up': 90, 'left': 180, 'down': 270}[d]
    just = [S('justify'), S('left'), S('bottom')] if d in ('right', 'up') else [S('justify'), S('right'), S('bottom')]
    items.append([S('label'), net, [S('at'), r(x), r(y), ang], [S('fields_autoplaced'), S('yes')],
                  [S('effects'), [S('font'), [S('size'), 1.27, 1.27]], just], [S('uuid'), U()]])

def global_label(net, x, y, d):
    ang = {'right': 0, 'up': 90, 'left': 180, 'down': 270}[d]
    just = [S('justify'), S('left')] if d in ('right', 'up') else [S('justify'), S('right')]
    items.append([S('global_label'), net, [S('shape'), S('passive')], [S('at'), r(x), r(y), ang], [S('fields_autoplaced'), S('yes')],
                  [S('effects'), [S('font'), [S('size'), 1.27, 1.27]], just], [S('uuid'), U()],
                  [S('property'), 'Intersheetrefs', '${INTERSHEET_REFS}', [S('at'), r(x), r(y), 0], [S('hide'), S('yes')],
                   [S('show_name'), S('no')], [S('do_not_autoplace'), S('no')], [S('effects'), [S('font'), [S('size'), 1.27, 1.27]]]]])

def no_connect(x, y):
    items.append([S('no_connect'), [S('at'), r(x), r(y)], [S('uuid'), U()]])

def text(t, x, y, size=1.27, bold=False):
    font = [S('font'), [S('size'), size, size]]
    if bold: font.append([S('bold'), S('yes')])
    items.append([S('text'), t, [S('exclude_from_sim'), S('no')], [S('at'), x, y, 0],
                  [S('effects'), font, [S('justify'), S('left'), S('bottom')]], [S('uuid'), U()]])

DIRS = {0: 'left', 180: 'right', 90: 'down', 270: 'up'}   # Pin-Winkel -> Richtung des Stummels
VEC = {'left': (-1, 0), 'right': (1, 0), 'up': (0, -1), 'down': (0, 1)}

def part(ref, lib_id, value, x, y, conns, footprint=None, rot=0, extra=None, stub=STUB, stubs=None):
    """Symbol setzen und jeden Pin per Stummel mit Label/Power-Symbol verbinden.
    conns: {Pinnummer oder Pinname: Netz | None (= nicht verbunden)}"""
    place_symbol(ref, lib_id, value, x, y, footprint, rot, extra)
    plist = pins(lib_id)
    done = set()
    for key, net in conns.items():
        match = [p for p in plist if p[0] == key] or [p for p in plist if p[1] == key]
        if not match: raise KeyError(f'{ref}: Pin {key} nicht gefunden')
        for p in match:
            if p[6]: continue          # versteckte, gestapelte Pins (z. B. GND/EP) hängen am sichtbaren Pin
            no, name, px, py, ang = p[0], p[1], p[2], p[3], int(p[4])
            if rot:
                # nur 90/180/270 um den Ursprung, gegen den Uhrzeigersinn (Bibliothekskoordinaten)
                for _ in range(rot // 90):
                    px, py = -py, px
                ang = (ang + rot) % 360
            X, Y = x + px, y - py
            d = DIRS[ang]
            done.add(no)
            if net is None:
                no_connect(X, Y); continue
            dx, dy = VEC[d]
            L = (stubs or {}).get(no, (stubs or {}).get(name, stub))
            ex, ey = X + dx * L, Y + dy * L
            wire(X, Y, ex, ey)
            if net in POWER and d in ('left', 'right'):
                # waagrechter Pin: senkrecht abknicken, wenn Platz; sonst globales Label
                down = (net == 'GND')
                sy = 1 if down else -1
                side = [(p2[2], p2[3]) for p2 in plist if p2[0] != no and not p2[6] and DIRS[int(p2[4])] == d]
                blocked = any(0 < (y - q[1] - Y) * sy <= 2 * 2.54 + 0.01 for q in side)
                if blocked:
                    global_label(net, ex, ey, d)
                else:
                    wire(ex, ey, ex, ey + sy * 2.54)
                    power(net, ex, ey + sy * 2.54, 'down' if down else 'up')
            elif net in POWER: power(net, ex, ey, d)
            else: label(net, ex, ey, d)
            expect[(ref, no)] = net
    missing = [p for p in plist if p[0] not in done and not p[6]]
    if missing: raise ValueError(f'{ref}: Pins ohne Zuordnung: {[(p[0], p[1]) for p in missing]}')

FP_R = 'Resistor_SMD:R_0805_2012Metric'
FP_R1206 = 'Resistor_SMD:R_1206_3216Metric'
FP_C = 'Capacitor_SMD:C_0805_2012Metric'
def hdr(n): return f'Connector_PinHeader_2.54mm:PinHeader_1x{n:02d}_P2.54mm_Vertical'
def R(ref, val, x, y, n1, n2, fp=FP_R): part(ref, 'Device:R', val, x, y, {'1': n1, '2': n2}, fp)
def C(ref, val, x, y, n1, n2, fp=FP_C, pol=False):
    part(ref, 'Device:C_Polarized' if pol else 'Device:C', val, x, y, {'1': n1, '2': n2}, fp)

# ---------------- Versorgung ----------------
text('Versorgung aus dem Gleis', 25.4, 30.48, 2, True)
part('J1', 'Connector_Generic:Conn_01x02', 'TRACK', 33.02, 48.26, {'1': 'TRACK_A', '2': 'TRACK_B'}, 'TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal')
part('D1', 'Diode_Bridge:DF10S', 'DF10S', 63.5, 50.8, {'1': 'VS', '2': 'GND', '4': 'TRACK_A', '3': 'TRACK_B'}, 'Diode_SMD:Diode_Bridge_Vishay_DFS', stubs={'1': 5.08, '2': 5.08})
part('D2', 'Diode:SMAJ18A', 'SMBJ18A', 93.98, 50.8, {'1': 'VS', '2': 'GND'}, 'Diode_SMD:D_SMB')
C('C1', '47µ/35V', 109.22, 50.8, 'VS', 'GND', 'Capacitor_THT:CP_Radial_D6.3mm_P2.50mm', pol=True)
C('C2', '100n/50V', 121.92, 50.8, 'VS', 'GND')
part('U1', 'Regulator_Linear:NCP1117-5.0_SOT223', 'NCP1117ST50T3G', 147.32, 48.26, {'VI': 'VS', 'VO': '+5V', 'GND': 'GND'}, stubs={'VI': 7.62, 'VO': 7.62})
C('C3', '10µ/16V Tantal', 172.72, 50.8, '+5V', 'GND', 'Capacitor_Tantalum_SMD:CP_EIA-3528-21_Kemet-B', pol=True)
text('TVS: Werte prüfen, Gleisspannung messen (siehe PoC.md)', 76.2, 68.58)
text('C3: Tantal, NCP1117 braucht etwas ESR', 160.02, 68.58)

# PWR_FLAGs für VS und GND
place_symbol('#FLG01', 'power:PWR_FLAG', 'PWR_FLAG', 195.58, 40.64, hide_ref=True)
wire(195.58, 40.64, 195.58, 45.72); wire(195.58, 45.72, 200.66, 45.72); power('VS', 200.66, 45.72, 'up')
place_symbol('#FLG02', 'power:PWR_FLAG', 'PWR_FLAG', 210.82, 40.64, hide_ref=True)
wire(210.82, 40.64, 210.82, 45.72); power('GND', 210.82, 45.72, 'down')

# ---------------- DCC-Eingang ----------------
text('DCC-Eingang', 25.4, 88.9, 2, True)
R('R1', '22k', 45.72, 101.6, 'TRACK_A', 'DCC_22K')
R('R2', '47k', 66.04, 101.6, 'TRACK_A', 'DCC_47K')
part('JP1', 'Jumper:Jumper_3_Open', 'DCC_R', 55.88, 119.38, {'1': 'DCC_22K', '3': 'DCC_47K', '2': 'DCC'}, hdr(3))
text('Jumper 1-2: 22 kΩ, 2-3: 47 kΩ, offen: DCC getrennt', 25.4, 134.62)

# ---------------- LED-Ausgang und PROG ----------------
text('LED-Ausgang und PROG-Taster', 25.4, 152.4, 2, True)
part('Q1', 'Transistor_FET:2N7002K', '2N7002K', 58.42, 172.72, {'G': 'LED_GATE', 'D': 'LED_K', 'S': 'GND'})
R('R3', '100k', 38.1, 180.34, 'LED_GATE', 'GND')
part('J2', 'Connector_Generic:Conn_01x02', 'LED', 88.9, 170.18, {'1': '+5V', '2': 'LED_K'}, hdr(2))
text('LED mit Vorwiderstand extern', 76.2, 160.02)
part('SW1', 'Switch:SW_Push', 'PROG', 55.88, 203.2, {'1': 'PROG', '2': 'GND'}, 'Button_Switch_THT:SW_PUSH_6mm')

# ---------------- Mikrocontroller ----------------
text('Mikrocontroller ATtiny1614, 20 MHz intern', 134.62, 88.9, 2, True)
part('U2', 'rca_Controller:ATtiny1614-SS', 'ATtiny1614-SSNR', 167.64, 124.46, {
    'VCC': '+5V', 'GND': 'GND',
    'PA4/~{SS}': 'ENN', 'PA5': 'DIAG', 'PA6/DAC': 'PROG', 'PA7': 'DCC',
    'PB3/RXD': 'PDN_UART', 'PB2/TXD': 'UART_TX', 'PB1/SDA': 'DIR', 'PB0/SCL': 'STEP',
    'PA0/UPDI': 'UPDI', 'PA1/MOSI': 'EXT_PA1', 'PA2/MISO': 'EXT_PA2', 'PA3/SCK': 'LED_GATE'}, stub=5.08)
C('C4', '100n', 203.2, 104.14, '+5V', 'GND')
R('R5', '1k', 134.62, 160.02, 'UART_TX', 'PDN_UART')
text('UART: TX über 1 kΩ, RX direkt an PDN_UART', 109.22, 172.72)
R('R6', '10k', 215.9, 104.14, '+5V', 'ENN')
text('ENN-Pull-up: Endstufe aus bis zur Konfiguration', 195.58, 90.17)

# ---------------- Programmierung, Debug, Erweiterung ----------------
text('Programmierung, Debug, Erweiterung', 134.62, 190.5, 2, True)
R('R4', '470', 154.94, 208.28, 'UPDI', 'UPDI_CONN')
part('J3', 'Connector_Generic:Conn_01x03', 'UPDI', 182.88, 208.28, {'1': 'GND', '2': '+5V', '3': 'UPDI_CONN'}, hdr(3), stub=7.62, stubs={'1': 2.54, '2': 2.54})
part('J5', 'Connector_Generic:Conn_01x02', 'DEBUG', 182.88, 233.68, {'1': 'GND', '2': 'PDN_UART'}, hdr(2), stub=7.62, stubs={'1': 2.54})
part('J4', 'Connector_Generic:Conn_01x04', 'EXT', 223.52, 210.82, {'1': 'GND', '2': '+5V', '3': 'EXT_PA1', '4': 'EXT_PA2'}, hdr(4), stub=7.62, stubs={'1': 2.54, '2': 2.54})
text('UPDI: Atmel-ICE oder SerialUPDI, R4 optional (0 Ω)', 134.62, 246.38)
text('DEBUG: nur FTDI-RX anschließen', 134.62, 250.19)
text('EXT: PA1 später VS-Messung, PA2 Endlagensensor', 134.62, 254.0)

# ---------------- Schrittmotor-Treiber ----------------
text('Schrittmotor-Treiber TMC2226, UART-Adresse 0', 266.7, 30.48, 2, True)
part('U3', 'rca_Power:TMC2226-SA', 'TMC2226-SA', 322.58, 114.3, {
    'VS': 'VS', 'GND': 'GND', '5VOUT': 'TMC_5V', 'VCC_IO': '+5V', 'NC': 'GND',
    'CPO': 'CPO', 'CPI': 'CPI', 'VCP': 'VCP', 'CLK': 'GND', 'PDN_UART': 'PDN_UART',
    'STEP': 'STEP', 'DIR': 'DIR', 'MS1_AD0': 'GND', 'MS2_AD1': 'GND', '~{EN}': 'ENN',
    'STDBY': 'GND', 'DIAG': 'DIAG', 'INDEX': None, 'VREF': 'VREF', 'SPREAD': 'GND',
    'OA1': 'MOT_A1', 'OA2': 'MOT_A2', 'OB1': 'MOT_B1', 'OB2': 'MOT_B2', 'BRA': 'SENSE_A', 'BRB': 'SENSE_B'}, stub=5.08,
    stubs={'19': 5.08, '11': 10.16, '26': 5.08, '3': 12.7, '6': 5.08, '13': 5.08})
C('C5', '22n/50V', 274.32, 58.42, 'CPO', 'CPI')
C('C6', '100n/50V', 287.02, 58.42, 'VS', 'VCP')
C('C7', '2.2µ', 299.72, 58.42, 'TMC_5V', 'GND')
C('C8', '100n', 312.42, 58.42, '+5V', 'GND')
C('C9', '100n/50V', 340.36, 58.42, 'VS', 'GND')
C('C10', '100n/50V', 353.06, 58.42, 'VS', 'GND')
text('C9, C10 direkt an VS (Pin 3, 26)', 335.28, 71.12)
HDR22 = 'Connector_PinHeader_2.54mm:PinHeader_2x02_P2.54mm_Vertical'
for i, (coil, y, refs, jp) in enumerate([('A', 152.4, ('R7', 'R8', 'R9'), 'JP2'), ('B', 195.58, ('R10', 'R11', 'R12'), 'JP3')]):
    s = f'SENSE_{coil}'
    R(refs[0], '1.0', 345.44, y, s, 'GND', FP_R1206)
    R(refs[1], '3.3', 353.06, y, s, f'{s}_3R3', FP_R1206)
    R(refs[2], '2.2', 360.68, y, s, f'{s}_2R2', FP_R1206)
    part(jp, 'Connector_Generic:Conn_02x02_Odd_Even', f'R_SENSE_{coil}', 391.16, y - 1.27,
         {'1': f'{s}_3R3', '2': 'GND', '3': f'{s}_2R2', '4': 'GND'}, HDR22, stub=2.54)
text('R_sense: 1,0 Ω fest, per Jumper 3,3 Ω / 2,2 Ω parallel (1206, 1 %)', 246.38, 190.5)
text('offen 1,0 Ω | 1-2: 0,77 Ω | 3-4: 0,69 Ω | beide: 0,57 Ω', 246.38, 194.31)
R('R13', '10k', 269.24, 165.1, 'TMC_5V', 'VREF')
R('R14', '10k', 281.94, 165.1, 'VREF', 'GND')
text('VREF = 2,5 V; alternativ intern (GCONF.I_scale_analog = 0)', 246.38, 182.88)
part('J6', 'Connector_Generic:Conn_01x04', 'MOTOR', 389.89, 104.14, {'1': 'MOT_A1', '2': 'MOT_A2', '3': 'MOT_B1', '4': 'MOT_B2'}, hdr(4))
part('J7', 'Connector_Generic:Conn_01x04', 'MOTOR_PADS', 389.89, 124.46, {'1': 'MOT_A1', '2': 'MOT_A2', '3': 'MOT_B1', '4': 'MOT_B2'}, 'rca_Connectors_Board:SolderPads_1x04_P2.54mm_SMD')
text('Motor: Stiftleiste J6 oder Lötpads J7', 368.3, 137.16)
text('Exposed Pad = GND, viele Vias', 309.88, 160.02)

# ---------------- zusammenbauen ----------------
tpl = parse(open(TEMPLATE).read())
out = [S('kicad_sch')]
for e in tpl[1:]:
    if isinstance(e, list) and e[0] == 'uuid': out.append([S('uuid'), ROOT]); continue
    if isinstance(e, list) and e[0] == 'title_block':
        out.append([S('title_block'), [S('title'), 'SlowThrow PoC – ATtiny1614 + TMC2226'], [S('date'), '2026-12-09'],
                    [S('rev'), 'v1.0'], [S('company'), 'RC-Art Solutions'], [S('comment'), 1, 'Testplatine Proof of Concept']])
        continue
    if isinstance(e, list) and e[0] == 'lib_symbols':
        out.append([S('lib_symbols')] + [flat(l) for l in sorted(lib_ids)])
        out.extend(items)
        continue
    out.append(e)
open(OUT, 'w').write(dump(out) + '\n')
import json
json.dump({f'{k[0]}:{k[1]}': v for k, v in expect.items()}, open(OUT + '.expect.json', 'w'), indent=0)
print('Symbole:', len([i for i in items if i[0] == 'symbol']), 'Labels:', len([i for i in items if i[0] == 'label']))
