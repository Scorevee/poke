# nom, vida, atac, atac.esp, defensa, defensa.esp, velocitat
pokemons_h = [
    # Planta
    ['Leafeon',    65, 110,  60, 130,  65,  95],
    ['Serperior',  75,  75,  75,  95,  95, 113],
    ['Sceptile',   70,  85, 105,  65,  85, 120],

    # Foc
    ['Flareon',    65, 130,  95,  60, 110,  65],
    ['Typhlosion', 78,  84, 109,  78,  85, 100],
    ['Torkoal',    70,  85,  85, 140,  70,  20],

    # Aigua
    ['Vaporeon',   95,  65, 110,  60,  95,  65],
    ['Milotic',    70,  60, 100,  79, 125,  81],
    ['Floatzel',   85, 105,  85,  55,  50, 115],
]

# Tipus de cada Pokémon
tipus_pokemon = {
    'Leafeon': 'Planta', 'Serperior': 'Planta', 'Sceptile': 'Planta',
    'Flareon': 'Foc', 'Typhlosion': 'Foc', 'Torkoal': 'Foc',
    'Vaporeon': 'Aigua', 'Milotic': 'Aigua', 'Floatzel': 'Aigua',
}

# nom, tipus, poder, categoria
# Físic = atac / defensa      Especial = atac.esp / defensa.esp
atacs = [
    ['Energibola',   'Planta', 90, 'Especial'],
    ['Hoja aguda',   'Planta', 90, 'Físic'],
    ['Patada ignea', 'Foc',    90, 'Físic'],
    ['Lanzallamas',  'Foc',    90, 'Especial'],
    ['Aquacola',     'Aigua',  90, 'Físic'],
    ['Agua lodosa',  'Aigua',  90, 'Especial'],
    ['Antojo',       'Normal', 60, 'Físic'],
    ['Canon',        'Normal', 60, 'Especial'],
]

# multiplicador[tipus de l'atac][tipus del Pokémon que rep el cop]
multiplicador = {
    'Foc':    {'Foc': 0.5, 'Aigua': 0.5, 'Planta': 2,   'Normal': 1},
    'Aigua':  {'Foc': 2,   'Aigua': 0.5, 'Planta': 0.5, 'Normal': 1},
    'Planta': {'Foc': 0.5, 'Aigua': 2,   'Planta': 0.5, 'Normal': 1},
    'Normal': {'Foc': 1,   'Aigua': 1,   'Planta': 1,   'Normal': 1},
}

FACTOR_DANY = 5   # puja'l per fer els combats més curts, baixa'l per fer-los més llargs


def buscar(nom):
    for p in pokemons_h:
        if p[0] == nom:
            return p


def atacs_del_pokemon(nom):
    # 2 atacs del seu tipus + els 2 normals
    return [a for a in atacs if a[1] == tipus_pokemon[nom] or a[1] == 'Normal']


def calcular_dany(atacant, atac, defensor):
    nom_atac, tipus_atac, poder, categoria = atac
    a = buscar(atacant)
    d = buscar(defensor)
    if categoria == 'Físic':
        atac_stat = a[2]
        def_stat = d[4]
    else:
        atac_stat = a[3]
        def_stat = d[5]
    mult = multiplicador[tipus_atac][tipus_pokemon[defensor]]
    dany = ((poder * atac_stat / 50) / def_stat + 2) * mult * FACTOR_DANY
    return int(dany), mult