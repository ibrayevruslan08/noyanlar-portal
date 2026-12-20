# Builds units.json for the Noyanlar portal. Noyanlar publishes no price lists on its Drive, so every unit has price null
# ("цена по запросу"): the manager enters prices in the admin panel (server action setPrice) and agents can type a price in the calculator.
# New projects are listed by unit type (areas from the brochures); ready-to-move units are listed one by one with their own photos.
import json, os, re
here = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(here, '..', 'img')
UPD = '2026-12-20'
U = {}
def add(pid, id, t, rooms, label, floor='', gross=None, net=None, ter=None, roof=None, blk='', **kw):
    u = {'id': id, 'label': label, 'blk': blk, 't': t, 'rooms': rooms, 'floor': floor}
    for k, v in (('gross', gross), ('net', net), ('ter', ter), ('roof', roof)):
        if v: u[k] = v
    u.update(kw); u.update({'st': 'a', 'price': None, 'upd': UPD})
    U.setdefault(pid, []).append(u)

# Ocean Life (no areas in the brochure)
add('oc', 'ST', 'st', 'Студия', '', 'Блоки A–D')
add('oc', '11', 'a11', '1+1', '', 'Блоки A–D')
add('oc', '21', 'a21', '2+1', '', 'Блоки A–D')
add('oc', 'PH', 'ph', 'Пентхаус', '', 'Верхние этажи')
# Olea Residence: brochure areas (gross m² + balcony/terrace m²)
for id, t, r, g, b in [('11-50', 'a11', '1+1', 50, 11), ('11-54', 'a11', '1+1', 54, 6), ('11-58', 'a11', '1+1', 58, 11),
                       ('21-58', 'a21', '2+1', 58, 6), ('21-66', 'a21', '2+1', 66, 6.5), ('21-70', 'a21', '2+1', 70, 15.5), ('21-78', 'a21', '2+1', 78, 6.5),
                       ('31-66', 'a31', '3+1', 66, 5.5), ('31-75', 'a31', '3+1', 75, 5), ('31-104', 'a31', '3+1', 104, 6),
                       ('PH21-78', 'ph', '2+1', 78, 54), ('PH21-81', 'ph', '2+1', 81, 91), ('PH21-84', 'ph', '2+1', 84, 43.5), ('PH21-93', 'ph', '2+1', 93, 91), ('PH31-150', 'ph', '3+1', 150, 91.6)]:
    add('ol', id, t, r, ((r + ' · ') if t == 'ph' else '') + str(g).replace('.', ',') + ' м²', 'Последний этаж с террасой' if t == 'ph' else '', gross=g, ter=b)
# La Palazzo
add('lp', 'DIMORA', 'dm', '4+1', '', 'Отдельная вилла с бассейном, 1 этаж 108 м²')
add('lp', 'CASA-DUO', 'cd', '3+1', '', 'Полуотдельный триплекс')
add('lp', 'STANZA-31', 'st', '3+1', '3+1', '1–2 этаж')
add('lp', 'STANZA-21', 'st', '2+1', '2+1', '3–4 этаж')
add('lp', 'STANZA-PH', 'sph', '1+1', '', '5 этаж')
add('lp', 'BREZZA-31', 'bz', '3+1', '3+1', '4-этажный дом')
add('lp', 'BREZZA-21', 'bz', '2+1', '2+1', '4-этажный дом')
# Solmaris
add('sm', 'VILLA', 'v4', '4+1', '', 'Цоколь, 1 этаж, антресоль, 2 этаж, крыша')
# Four Seasons Life III
add('f3', 'ST', 'ts', 'Студия', '', 'Sea Breeze, Sea Stone')
add('f3', 'LOFT', 'lf', '1+1', '', '')
add('f3', '11', 'a11', '1+1', '', 'Sea Storm, Sea Breeze, Sea Stone')
add('f3', '21', 'a21', '2+1', '', 'Sea Swan, Sea Star')
# Sea Breeze
add('sb', 'ST', 'st', 'Студия', '', '')
add('sb', 'ST-PH', 'sph', 'Студия', '', 'Последний этаж')
# The Blue Residence
add('br', '11', 'a11', '1+1', '', 'Блоки Pacific A, Azure C1–C3, Artic D')
add('br', '21', 'a21', '2+1', '', 'Блоки Pacific A, Azure C1–C3, Artic D')
add('br', '31', 'a31', '3+1', '', 'Блоки Pacific A, Azure C1–C3, Artic D')
add('br', 'PH', 'ph', 'Пентхаус', '', 'Pacific A, Artic D')
# Sky Diora
add('sd', '11', 'a11', '1+1', '63 м²', 'Блоки East и West', gross=63)
add('sd', '21', 'a21', '2+1', '75 м²', 'Блоки East и West', gross=75)
add('sd', '21-LOFT', 'l21', '2+1', '75 м²', 'Блоки East и West, верхний уровень', gross=75)
# Auralux (brochure: gross / net / terrace)
add('au', '21-A', 'a21', '2+1', 'тип A', '1 этаж', gross=105, net=85, ter=23)
add('au', '21-B', 'a21', '2+1', 'тип B', '1 этаж', gross=105, net=81, ter=15)
add('au', '11-C', 'a11', '1+1', 'тип C', '1 этаж', gross=55, net=47, ter=15)
add('au', '12-A', 'l12', '1+2', 'тип A', '2 этаж и антресоль', gross=115, net=87, ter=19, roof=29)
add('au', '12-B', 'l12', '1+2', 'тип B', '2 этаж и антресоль')
add('au', '12-C', 'l12', '1+2', 'тип C', '2 этаж и антресоль')
# Ready to move in: one unit per Drive folder, with its own photos
KEEP1 = {'angel-towers-a-blok-a-38', 'park-residence-i-blok-no-29', 'park-residence-k-blok-no-27', 'sea-life-plus-sea-shell-5-26'}
CX = [('angel-towers', 'at', 'Angel Towers'), ('park-residence', 'pr', 'Park Residence'), ('royal-life', 'rl', 'Royal Life'), ('royal-point', 'rp', 'Royal Point'),
      ('royal-sun-elite', 're', 'Royal Sun Elite'), ('royal-sun-royal-sun-river', 'rr', 'Royal Sun River'), ('sea-life-plus', 'sl', 'Sea Life Plus')]
for slug, folder in json.load(open(os.path.join(here, '..', '..', 'noy-work', 'ready_units.json')) if os.path.exists(os.path.join(here, '..', '..', 'noy-work', 'ready_units.json')) else []):
    cx = next(c for c in CX if slug.startswith(c[0]))
    parts = folder.strip('/').split('/')
    last = parts[-1]
    m = re.match(r'^(Royal Sun River|Sea Shell|Sea View)\s+(.+)$', last)
    if m: blk, num = m.group(1), m.group(2)
    else:
        num = re.sub(r'(?i)^(no[- ]?|pos[- ]?)', '', last).strip().replace(' ', '-').upper()
        sub = [p for p in parts[1:-1] if p.lower() != 'photos']
        blk = re.sub(r'(?i)\s*blok', '', sub[-1]).strip().title() if sub else ''
        if len(blk) == 1 and num.startswith(blk + '-'): num = num[len(blk) + 1:]
    uid = (cx[1] + '-' + (blk.replace(' ', '') + '-' if blk else '') + num).upper()
    order = (1, 2, 3) if slug in KEEP1 else (2, 3, 1)  # the first photo in most folders is the front door
    photos = [f'rd-{slug}-{i}' for i in order if os.path.exists(os.path.join(IMG, f'rd-{slug}-{i}.jpg'))]
    label = ('Блок ' + blk + ' · № ' + num) if len(blk) == 1 else ((blk + ' · ' if blk else '') + ('№ ' + num if re.match(r'^\d+$', num) else num))
    add('rd', uid, cx[1], '', label, '', blk=blk, photos=photos)
json.dump(U, open(os.path.join(here, 'units.json'), 'w'), ensure_ascii=False, indent=0)
print({k: len(v) for k, v in U.items()})
