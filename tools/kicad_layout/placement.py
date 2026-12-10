# Platzierung in Platinenkoordinaten (mm, Ursprung oben links), Winkel in Grad gegen den Uhrzeigersinn
W, H = 95, 65
OX, OY = 100, 100
D = 8  # Versatz des TMC-Blocks nach rechts gegenüber dem ersten Entwurf
PLACE = {
    # Versorgung
    'J1': (6, 13, -90), 'D1': (18.5, 15.5, 180), 'D2': (18.5, 22.3, 0),
    'C1': (6.5, 26.5, 0), 'C2': (13, 23.3, 180), 'U1': (19, 29, 0), 'C3': (19, 35.5, 270),
    # Kontroll-LEDs
    'D4': (4.5, 32.5, 270), 'R16': (4.5, 36.2, 90), 'D5': (8, 32.5, 270), 'R17': (8, 36.2, 90),
    # DCC-Eingang
    'R1': (27, 5, 0), 'R2': (27, 8, 0), 'JP1': (32, 6, 90),
    # Mikrocontroller
    'U2': (34, 24, 0), 'C4': (34, 17.5, 0), 'R6': (28, 22, 0), 'R22': (28, 26, 180), 'R5': (40.5, 30, 90), 'R4': (40.5, 20, 90),
    # STEP/INDEX
    'J15': (46, 38, 90), 'R21': (47.5, 33.5, 180), 'R20': (52, 33.5, 90),
    # Bedienung, LED-Ausgang
    'SW1': (9, 46, 0), 'Q1': (21.5, 48.5, 0), 'R3': (25.5, 48.5, 0),
    'J13': (20, 57, 90), 'D3': (21.5, 52.5, 0), 'R15': (25.5, 52.5, 0),
    # Anschlüsse unten
    'J3': (32, 57, 90), 'J16': (42, 57, 90), 'J4': (52, 57, 90), 'J14': (65, 57, 90),
    # Spannungsmessung VS
    'R18': (63, 52, 90), 'R19': (68.5, 52, 0), 'C11': (74, 52, 0),
    # TMC2226
    'U3': (56 + D, 27, 0),
    'C10': (47.5 + D, 22.5, 90), 'C5': (47.5 + D, 27, 90), 'C6': (45 + D, 27, 270), 'C7': (47.5 + D, 31, 180),
    'C9': (65 + D, 22.5, 0), 'C8': (65 + D, 31, 0), 'R13': (68 + D, 27, 90), 'R14': (68 + D, 31, 90),
    'R7': (62.5 + D, 16.6, 90), 'R8': (65 + D, 16.6, 90), 'R9': (67.5 + D, 16.6, 90), 'JP2': (73, 12, 90),
    'R10': (44.5 + D, 16.6, 90), 'R11': (47 + D, 16.6, 90), 'R12': (49.5 + D, 16.6, 90), 'JP3': (51.5, 12, 90),
    'J7': (54 + D, 4, 0), 'J6': (50.19 + D, 7.9, 90),
    # Konfigurations-Jumper
    'J8': (58, 40, 0), 'J9': (61.81, 40, 0), 'J10': (65.62, 40, 0), 'J11': (69.43, 40, 0), 'J12': (76.5, 40, 0),
}
F, B = 'F', 'B'
def pins(xs, y, labels, rot=90, size=1.0):
    return [(l, x, y, dict(rot=rot, size=size, just='right')) for x, l in zip(xs, labels)]
def row(x0, y, labels):
    return pins([x0 + 2.54 * i for i in range(len(labels))], y, labels)
TEXTS = [
    ('TRACK', 12.2, 9.8, dict(just='left')),
    ('VS', 4.5, 39.8, {}), ('5V', 8, 39.8, {}),
    ('22k', 32, 3.6, {}), ('47k', 37.08, 3.6, {}), ('DCC', 34.54, 8.6, {}),
    ('SENSE B', 49.9, 9.46, dict(just='right')), ('SENSE A', 77.3, 9.46, dict(just='left')),
    ('3,3', 49.9, 12, dict(just='right')), ('2,2', 55.8, 12, dict(just='left')),
    ('3,3', 71.4, 12, dict(just='right')), ('2,2', 77.3, 12, dict(just='left')),
    ('A1', 50.19 + D, 1.35, {}), ('A2', 52.73 + D, 1.35, {}), ('B1', 55.27 + D, 1.35, {}), ('B2', 57.81 + D, 1.35, {}),
    ('MOTOR', 67.8, 4, dict(just='left')),
    ('PROG', 12.25, 43.6, {}),
    # Konfigurations-Jumper: Pin 1 +5V, Pin 3 GND
    ('5V', 56, 40, dict(just='right')), ('GND', 56, 45.08, dict(just='right')),
    ('MS1', 58, 37.8, dict(rot=90, just='left')), ('MS2', 61.81, 37.8, dict(rot=90, just='left')),
    ('SPRD', 65.62, 37.8, dict(rot=90, just='left')), ('STBY', 69.43, 37.8, dict(rot=90, just='left')),
    ('VREF', 76.5, 37.8, dict(rot=90, just='left')),
    ('R14', 78.5, 40, dict(just='left')), ('VREF', 78.5, 42.54, dict(just='left')),
    ('GND', 78.5, 45.08, dict(just='left')),
    # STEP/INDEX
    # LED-Ausgang: Pin 1 Drain (-), Pin 2 Onboard-LED, Pin 3 +5V
] + row(46, 40, ['IDX', 'PB0', 'STEP']) + row(20, 59, ['-', 'OB', '+']) + [('LED', 22.54, 63.4, {})] \
  + row(32, 59, ['GND', '5V', 'UPDI']) + [('UPDI', 34.54, 63.4, {})] \
  + row(42, 59, ['TX', 'PDN', 'GND']) + [('UART', 44.54, 63.4, {})] \
  + row(52, 59, ['5V', 'PA1', 'PA2', 'GND']) + [('EXT', 55.81, 63.4, {})] \
  + row(65, 59, ['PA1', 'VS']) + [('MEAS', 66.27, 63.4, {})] + [
    ('PoC - ATtiny1614 w/ TMC2226', 91.008, 29.159, dict(rot=90, bold=True)),
    # Rückseite: Versionstext als Kupfer auf B.Cu (unter Lötstopplack)
    ('PoC v1.0  2026-12', 72.593, 60.02, dict(layer='BCu', bold=True)),
]
# (Bibliothek, Footprint, x, y, Rückseite, Drehung)
LOGOS = [
    ('SlowThrow_Logo', 'SlowThrow_Logo_8mm', 87.452, 33.731, False, 90),
    ('SlowThrow_Logo', 'SlowThrow_Logo_8mm', 29.413, 12.649, True, 0),
]

# Tabellen auf der Rückseite.
# rot=0: (x, y) ist die linke obere Ecke von hinten gesehen, d. h. x ist der größere Platinen-x-Wert; Zeilen nach unten.
# rot=90: (x, y) ist die Ecke mit kleinstem x und y; Zeilen laufen nach +x, Spalten nach +y, Text um 90° gedreht.
TABLES = [
    dict(x=77.931, y=9.452, rot=90, cols=[10, 12, 7], rows=[
        ['Jumper', '1-2', '2-3'],
        ['JP1', '22k', '47k'],
        ['J8-J11', 'High', 'Low'],
        ['J12', 'R14', 'Rx'],
        ['J13', 'Onboard-LED', '-'],
        ['J14', 'VS an PA1', '-'],
        ['J15', 'INDEX', 'STEP'],
    ]),
    dict(x=50.493, y=41.904, cols=[12, 10, 10], rows=[
        ['JP2/JP3', 'Rsense', 'Imax'],
        ['offen', '1,0R', '0,23A'],
        ['1-2', '0,77R', '0,29A'],
        ['3-4', '0,69R', '0,32A'],
        ['beide', '0,57R', '0,39A'],
    ]),
]
