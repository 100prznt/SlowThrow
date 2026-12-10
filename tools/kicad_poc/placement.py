# Platzierung in Platinenkoordinaten (mm, Ursprung oben links), Winkel in Grad gegen den Uhrzeigersinn
W, H = 75, 55
OX, OY = 100, 100
PLACE = {
    # Versorgung
    'J1': (6, 11, -90), 'D1': (18.5, 13.5, 180), 'D2': (18.5, 21, 0),
    'C1': (7, 24.5, 0), 'C2': (12.6, 21.3, 90), 'U1': (19, 29, 0), 'C3': (19, 35.5, 0),
    # DCC-Eingang
    'R1': (27, 5, 0), 'R2': (27, 8, 0), 'JP1': (32, 6, 90),
    # Mikrocontroller
    'U2': (34, 24, 0), 'C4': (34, 17.5, 0), 'R6': (28, 22, 90), 'R5': (40.5, 30, 90), 'R4': (40.5, 20, 90),
    # Bedienung, Anschlüsse
    'SW1': (9, 40, 0), 'J2': (19, 47, 90), 'Q1': (22, 41.5, 0), 'R3': (26, 41, 90),
    'J3': (27, 47, 90), 'J5': (36, 47, 90), 'J4': (43, 47, 90),
    # TMC2226
    'U3': (56, 27, 0),
    'C10': (49.6, 23.5, 90), 'C5': (49.6, 27.6, 90), 'C6': (47.2, 27.6, 90), 'C7': (49.6, 31.5, 90),
    'C9': (62.4, 23.8, 90), 'C8': (62.4, 28.5, 90), 'R13': (64.8, 28.5, 90), 'R14': (64.8, 32, 90),
    'R7': (62.5, 16.6, 90), 'R8': (65, 16.6, 90), 'R9': (67.5, 16.6, 90), 'JP2': (62, 9, 0),
    'R10': (44.5, 16.6, 90), 'R11': (47, 16.6, 90), 'R12': (49.5, 16.6, 90), 'JP3': (45, 9, 0),
    'J7': (54, 4, 0), 'J6': (72, 30, 0),
}
F, B = 'F', 'B'
def pins(xs, y, labels, rot=90, size=1.0):
    return [(l, x, y, dict(rot=rot, size=size, just='right')) for x, l in zip(xs, labels)]
TEXTS = [
    ('GLEIS', 9, 6.8, {}),
    ('22k', 32, 3.6, {}), ('47k', 37.08, 3.6, {}), ('DCC', 34.54, 8.6, {}),
    ('SENSE B', 45.6, 6.3, {}), ('SENSE A', 63.27, 6.3, {}),
    ('3,3', 42.3, 9, dict(just='right')), ('2,2', 42.3, 11.54, dict(just='right')),
    ('3,3', 59.3, 9, dict(just='right')), ('2,2', 59.3, 11.54, dict(just='right')),
    ('A1', 50.19, 1.35, {}), ('A2', 52.73, 1.35, {}), ('B1', 55.27, 1.35, {}), ('B2', 57.81, 1.35, {}),
    ('A1', 70.2, 30, dict(just='right')), ('A2', 70.2, 32.54, dict(just='right')),
    ('B1', 70.2, 35.08, dict(just='right')), ('B2', 70.2, 37.62, dict(just='right')),
    ('MOTOR', 72, 40.2, {}),
    ('PROG', 12.25, 37.6, {}),
] + pins([19, 21.54], 49, ['+', '-']) + [('LED', 20.27, 52.8, {})] \
  + pins([27, 29.54, 32.08], 49, ['GND', '5V', 'UPDI']) + [('UPDI', 29.54, 52.8, {})] \
  + pins([36, 38.54], 49, ['GND', 'TX']) + [('DEBUG', 37.27, 52.8, {})] \
  + pins([43, 45.54, 48.08, 50.62], 49, ['GND', '5V', 'PA1', 'PA2']) + [('EXT', 46.81, 52.8, {})] + [
    ('SlowThrow PoC v1.0', 67.5, 52.3, dict(just='right', bold=True)),
    # Rückseite
    ('SlowThrow PoC v1.0  2026-12', 37.5, 22.5, dict(layer=B, size=1.2, bold=True)),
    ('JP1: 1-2 22k, 2-3 47k', 63, 40.4, dict(layer=B)),
    ('JP2 (A) / JP3 (B)', 63, 42.4, dict(layer=B)),
    ('offen  1,0R  0,23A', 63, 44.2, dict(layer=B)),
    ('1-2   0,77R  0,29A', 63, 46.0, dict(layer=B)),
    ('3-4   0,69R  0,32A', 63, 47.8, dict(layer=B)),
    ('beide 0,57R  0,39A', 63, 49.6, dict(layer=B)),
]
LOGOS = [
    ('SlowThrow_Logo', 'SlowThrow_Logo_8mm', 37.5, 16, True),
    ('rca_Logos', 'rca_Logos_RCA_Solutions_15mm', 33, 33, True),
]
