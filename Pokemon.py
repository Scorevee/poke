import tkinter as tk
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from api_login import *
from Pokemon_stats import *
app = "Pokemon3v3"
pokemonj1 = []
pokemonj2 = []

### hola xavi

torn = 1
a=0

def sortir():
    finestra_mare.destroy()

finestra_mare = tk.Tk()
finestra_mare.title("Pokemon")
finestra_mare.geometry("1300x800")

def obrir_instruccions():
    # Creem la finestra secundària vinculada a la mare
    finestra_inst = tk.Toplevel(finestra_mare)
    finestra_inst.title("Instruccions")
    finestra_inst.geometry("800x350")
    finestra_inst.config(bg="black")
    # Contingut de la nova finestra
    msg = tk.Label(finestra_inst, text="Cada jugador podrà triar entre 9 pokémons\n diferents per a elegir els seus 3,\n 3 de foc, 3 d'aigua i 3 de planta.\n A cada moment només hi ha un Pokémon\n per jugador al camp. Guanya qui deixa\n l'altre jugador sense Pokémon vius.", font=("Arial", 20, "bold"), bg="black", fg="white")
    msg.pack(pady=40, padx=20)
   
    boto_tancar = tk.Button(finestra_inst, text="Tancar", command=finestra_inst.destroy)
    boto_tancar.pack()
    
def obrir_seleccio():
    global torn, foto_ty, foto_fl, foto_to, foto_mi, foto_va, foto_fo, foto_se, foto_le, foto_sc, label_torn, label_equips
    # Creem la finestra secundària vinculada a la mare
    finestra_selec = tk.Frame(finestra_mare, bg="orange")
    finestra_selec.place(x=0, y=0, width=1300, height=800)

    fons = tk.Canvas(finestra_selec, bg="orange", highlightthickness=0)
    fons.place(x=0, y=0, width=1300, height=800)

    # Contingut de la nova finestra
    #Label que indica el turno del jugador
    label_torn = tk.Label(finestra_selec, text=("J",torn), font=("Arial", 30, "bold"), bg="orange", fg="black")
    label_torn.place(x=800, y=600)
    label_equips = tk.Label(finestra_selec, text=(f"Jugador 1: {pokemonj1} | Jugador 2: {pokemonj2}"), font=("Arial", 15, "bold"), bg="orange", fg="black")
    label_equips.place(x=100, y=700)

    global boto_ty
    boto_ty = tk.Button(
        finestra_selec,
        text="Typhlosion",
        font=("Arial", 30, "bold"),
        bg="red",
        fg="white",
        disabledforeground="gray",     # color de la letra cuando está desactivado
        command=lambda: typhlosion(boto_ty)
    )
    
    boto_ty.pack()
    boto_ty.place(x=50, y=100)


    global boto_fl
    boto_fl = tk.Button(
        finestra_selec,
        text="Flaereon",
        font=("Arial", 30, "bold"),
        bg="red",
        fg="white",
        disabledforeground="gray",     # color de la letra cuando está desactivado
        command=lambda: flareon(boto_fl)
    )

    boto_fl.pack()
    boto_fl.place(x=350, y=100)


    global boto_to
    boto_to = tk.Button(
        finestra_selec,
        text="Torkoal",
        font=("Arial", 30, "bold"),
        bg="red",
        fg="white",
        disabledforeground="gray",     # color de la letra cuando está desactivado
        command=lambda: torkoal(boto_to)
    )

    boto_to.pack()
    boto_to.place(x=600, y=100)


    global boto_mi
    boto_mi = tk.Button(
        finestra_selec,
        text="Milotic",
        font=("Arial", 30, "bold"),
        bg="blue",
        fg="white",
        disabledforeground="gray",     # color de la letra cuando está desactivado
        command=lambda: Milotic(boto_mi)
    )

    boto_mi.pack()
    boto_mi.place(x=100, y=250)

    global boto_va
    boto_va = tk.Button(
        finestra_selec,
        text="Vaporeon",
        font=("Arial", 30, "bold"),
        bg="blue",
        fg="white",
        disabledforeground="gray",     # color de la letra cuando está desactivado
        command=lambda: Vaporeon(boto_va)
    )

    boto_va.pack()
    boto_va.place(x=335, y=250)

    global boto_fo
    boto_fo = tk.Button(
        finestra_selec,
        text="Floatzel",
        font=("Arial", 30, "bold"),
        bg="blue",
        fg="white",
        disabledforeground="gray",     # color de la letra cuando está desactivado
        command=lambda: Floatzel(boto_fo)
    )

    boto_fo.pack()
    boto_fo.place(x=600, y=250)

    global boto_se
    boto_se = tk.Button(
        finestra_selec,
        text="Serperior",
        font=("Arial", 30, "bold"),
        bg="green",
        fg="white",
        disabledforeground="gray",     # color de la letra cuando está desactivado
        command=lambda: Serperior(boto_se)
    )

    boto_se.pack()
    boto_se.place(x=75, y=400)
    
    global boto_le
    boto_le = tk.Button(
        finestra_selec,
        text="Leafeon",
        font=("Arial", 30, "bold"),
        bg="green",
        fg="white",
        disabledforeground="gray",     # color de la letra cuando está desactivado
        command=lambda: Leafeon(boto_le)
    )

    boto_le.pack()
    boto_le.place(x=350, y=400)

    global boto_sc
    boto_sc = tk.Button(
        finestra_selec,
        text="Sceptile",
        font=("Arial", 30, "bold"),
        bg="green",
        fg="white",
        disabledforeground="gray",     # color de la letra cuando está desactivado
        command=lambda: Sceptile(boto_sc)
    )
    boto_sc.pack()
    boto_sc.place(x=600, y=400)


#FOTOS
    #Typhlosion
    foto_ty = tk.PhotoImage(file="pokemon/157.png").zoom(5).subsample(4)
    img_ty = fons.create_image(800, 25, image=foto_ty, anchor="nw", state="hidden")
    def mostrar(event):
        fons.itemconfig(img_ty, state="normal")

    def amagar(event):
        fons.itemconfig(img_ty, state="hidden")

    boto_ty.bind("<Enter>", mostrar)
    boto_ty.bind("<Leave>", amagar) 


    #Flareon
    foto_fl = tk.PhotoImage(file="pokemon/136.png").zoom(3).subsample(2)
    img_fl = fons.create_image(725, -30, image=foto_fl, anchor="nw", state="hidden")
    def mostrar(event):
        fons.itemconfig(img_fl, state="normal")

    def amagar(event):
        fons.itemconfig(img_fl, state="hidden")

    boto_fl.bind("<Enter>", mostrar)
    boto_fl.bind("<Leave>", amagar)


    #Torkoal
    foto_to = tk.PhotoImage(file="pokemon/324.png").zoom(4).subsample(3)
    img_to = fons.create_image(800, 0, image=foto_to, anchor="nw", state="hidden")
    def mostrar(event):
        fons.itemconfig(img_to, state="normal")

    def amagar(event):
        fons.itemconfig(img_to, state="hidden")

    boto_to.bind("<Enter>", mostrar)
    boto_to.bind("<Leave>", amagar)

    #Milotic
    foto_mi = tk.PhotoImage(file="pokemon/VhJnxCo.png").zoom(4).subsample(3)
    img_mi = fons.create_image(750, 0, image=foto_mi, anchor="nw", state="hidden")
    def mostrar(event):
        fons.itemconfig(img_mi, state="normal")

    def amagar(event):
        fons.itemconfig(img_mi, state="hidden")

    boto_mi.bind("<Enter>", mostrar)
    boto_mi.bind("<Leave>", amagar)

    #Vaporeon
    foto_va = tk.PhotoImage(file="pokemon/134.png").zoom(5).subsample(4)
    img_va = fons.create_image(775, 0, image=foto_va, anchor="nw", state="hidden")
    def mostrar(event):
        fons.itemconfig(img_va, state="normal")

    def amagar(event):
        fons.itemconfig(img_va, state="hidden")

    boto_va.bind("<Enter>", mostrar)
    boto_va.bind("<Leave>", amagar)

    #Floatzel
    foto_fo = tk.PhotoImage(file="pokemon/419.png").zoom(4).subsample(3)
    img_fo = fons.create_image(800, 0, image=foto_fo, anchor="nw", state="hidden")
    def mostrar(event):
        fons.itemconfig(img_fo, state="normal")

    def amagar(event):
        fons.itemconfig(img_fo, state="hidden")

    boto_fo.bind("<Enter>", mostrar)
    boto_fo.bind("<Leave>", amagar)

    #Serpior
    foto_se = tk.PhotoImage(file="pokemon/800px-Serperior.png").zoom(5).subsample(4)
    img_se = fons.create_image(765, 10, image=foto_se, anchor="nw", state="hidden")
    def mostrar(event):
        fons.itemconfig(img_se, state="normal")

    def amagar(event):
        fons.itemconfig(img_se, state="hidden")

    boto_se.bind("<Enter>", mostrar)
    boto_se.bind("<Leave>", amagar)

    #Leafeon
    foto_le = tk.PhotoImage(file="pokemon/470.png").zoom(5).subsample(4)
    img_le = fons.create_image(785, 10, image=foto_le, anchor="nw", state="hidden")
    def mostrar(event):
        fons.itemconfig(img_le, state="normal")

    def amagar(event):
        fons.itemconfig(img_le, state="hidden")

    boto_le.bind("<Enter>", mostrar)
    boto_le.bind("<Leave>", amagar)

    #Sceptile
    foto_sc = tk.PhotoImage(file="pokemon/254.png").zoom(3).subsample(2)
    img_sc = fons.create_image(750, -10, image=foto_sc, anchor="nw", state="hidden")
    def mostrar(event):
        fons.itemconfig(img_sc, state="normal")

    def amagar(event):
        fons.itemconfig(img_sc, state="hidden")

    boto_sc.bind("<Enter>", mostrar)
    boto_sc.bind("<Leave>", amagar)

def actualitzar_torn():
    label_torn.config(text="J " + str(torn))
    label_equips.config(text=(f"Jugador 1: {pokemonj1} | Jugador 2: {pokemonj2}"))

    # Quan els dos tenen 3 Pokémon: bloquegem els botons i apareix el botó de combatre
    if len(pokemonj1) == 3 and len(pokemonj2) == 3:
        for b in [boto_ty, boto_fl, boto_to, boto_mi, boto_va, boto_fo, boto_se, boto_le, boto_sc]:
            b.config(state="disabled", bg="gray", disabledforeground="white")
        label_torn.config(text="Equips complets")
        boto_combat = tk.Button(finestra_mare, text="Combatre!", font=("Arial", 30, "bold"), bg="yellow", command=obrir_combat)
        boto_combat.place(x=800, y=520)

def typhlosion(boto_ty):
    global torn
    if torn == 1:
        pokemonj1.append("Typhlosion")
        torn = 2
    elif torn == 2:
        pokemonj2.append("Typhlosion")
        torn = 1
    boto_ty.config(state="disabled", bg="gray", disabledforeground="white")
    actualitzar_torn()
    print("Jugador 1:", pokemonj1)
    print("Jugador 2:", pokemonj2)

def flareon(boto_fl):
    global torn
    if torn == 1:
        pokemonj1.append("Flareon")
        torn = 2
    elif torn == 2:
        pokemonj2.append("Flareon")
        torn = 1
    boto_fl.config(state="disabled", bg="gray", disabledforeground="white")
    actualitzar_torn()
    print("Jugador 1:", pokemonj1)
    print("Jugador 2:", pokemonj2)
    
def torkoal(boto_to):
    global torn
    if torn == 1:
        pokemonj1.append("Torkoal")
        torn = 2
    elif torn == 2:
        pokemonj2.append("Torkoal")
        torn = 1
    boto_to.config(state="disabled", bg="gray", disabledforeground="white")
    actualitzar_torn()
    print("Jugador 1:", pokemonj1)
    print("Jugador 2:", pokemonj2)

def Milotic(boto_mi):
    global torn
    if torn == 1:
        pokemonj1.append("Milotic")
        torn = 2
    elif torn == 2:
        pokemonj2.append("Milotic")
        torn = 1
    boto_mi.config(state="disabled", bg="gray", disabledforeground="white")
    actualitzar_torn()
    print("Jugador 1:", pokemonj1)
    print("Jugador 2:", pokemonj2)

def Vaporeon(boto_va):
    global torn
    if torn == 1:
        pokemonj1.append("Vaporeon")
        torn = 2
    elif torn == 2:
        pokemonj2.append("Vaporeon")
        torn = 1
    boto_va.config(state="disabled", bg="gray", disabledforeground="white")
    actualitzar_torn()
    print("Jugador 1:", pokemonj1)
    print("Jugador 2:", pokemonj2)
    
def Floatzel(boto_fo):
    global torn
    if torn == 1:
        pokemonj1.append("Floatzel")
        torn = 2
    elif torn == 2:
        pokemonj2.append("Floatzel")
        torn = 1
    boto_fo.config(state="disabled", bg="gray", disabledforeground="white")
    actualitzar_torn()
    print("Jugador 1:", pokemonj1)
    print("Jugador 2:", pokemonj2)
    
def Serperior(boto_se):
    global torn
    if torn == 1:
        pokemonj1.append("Serperior")
        torn = 2
    elif torn == 2:
        pokemonj2.append("Serperior")
        torn = 1
    boto_se.config(state="disabled", bg="gray", disabledforeground="white")
    actualitzar_torn()
    print("Jugador 1:", pokemonj1)
    print("Jugador 2:", pokemonj2)
    
def Leafeon(boto_le):
    global torn
    if torn == 1:
        pokemonj1.append("Leafeon")
        torn = 2
    elif torn == 2:
        pokemonj2.append("Leafeon")
        torn = 1
    boto_le.config(state="disabled", bg="gray", disabledforeground="white")
    actualitzar_torn()
    print("Jugador 1:", pokemonj1)
    print("Jugador 2:", pokemonj2)

def Sceptile(boto_sc):
    global torn
    if torn == 1:
        pokemonj1.append("Sceptile")
        torn = 2
    elif torn == 2:
        pokemonj2.append("Sceptile")
        torn = 1
    boto_sc.config(state="disabled", bg="gray", disabledforeground="white")
    actualitzar_torn()
    print("Jugador 1:", pokemonj1)
    print("Jugador 2:", pokemonj2)

# =====================================================
#                      COMBAT
# =====================================================
# Les dades dels Pokémon, els atacs i el mal estan a Pokemon_stats.py
# (buscar, atacs_del_pokemon i calcular_dany vénen d'allà)

# Foto de cada Pokémon
fotos_pokemon = {
    "Typhlosion": "pokemon/157.png",
    "Flareon": "pokemon/136.png",
    "Torkoal": "pokemon/324.png",
    "Milotic": "pokemon/VhJnxCo.png",
    "Vaporeon": "pokemon/134.png",
    "Floatzel": "pokemon/419.png",
    "Serperior": "pokemon/800px-Serperior.png",
    "Leafeon": "pokemon/470.png",
    "Sceptile": "pokemon/254.png",
}

# Color de cada tipus
colors_tipus = {"Foc": "#e8553d", "Aigua": "#3b8fe0", "Planta": "#4caf6a", "Normal": "#a9b4c7"}

# ---------- Tecles ----------
# Jugador 1 (esquerra):  Q W / A S per atacar,  Z X per canviar de Pokémon
# Jugador 2 (dreta):     I O / K L per atacar,  N M per canviar de Pokémon
tecles_atac = {1: ["Q", "W", "A", "S"], 2: ["I", "O", "K", "L"]}
tecles_canvi = {1: ["Z", "X"], 2: ["N", "M"]}

# ---------- Variables del combat ----------
equips = {}                       # equips[1] = Pokémon del jugador 1, equips[2] = els del jugador 2
vida = {}                         # vida["Typhlosion"] = vida que li queda
actiu = {1: 0, 2: 0}              # posició (0, 1 o 2) del Pokémon que està lluitant de cada jugador
accio = {1: None, 2: None}        # el que ha triat cada jugador aquest torn
forcat = {1: False, 2: False}     # True = el seu Pokémon ha caigut i ha de triar-ne un altre
num_torn = 1
fi_partida = False
registre = []                     # missatges del combat
fotos_combat = {}                 # guardem les fotos aquí perquè Python no les esborri

# ---------- Elements de la pantalla (un per cada jugador: 1 i 2) ----------
lbl_nom = {}
lbl_tipus = {}
lbl_ps = {}
barra_vida = {}
lbl_foto = {}
lbl_missatge = {}
botons_atac = {}
botons_canvi = {}


# ---------- Funcions petites per fer el codi més fàcil ----------

def altre(j):
    # El rival: si sóc el jugador 1, el rival és el 2, i al revés
    if j == 1:
        return 2
    return 1


def pokemon_actiu(j):
    # Nom del Pokémon que està lluitant del jugador j
    return equips[j][actiu[j]]


def pokemons_banqueta(j):
    # Els 2 Pokémon que no estan lluitant
    banqueta = []
    for nom in equips[j]:
        if nom != pokemon_actiu(j):
            banqueta.append(nom)
    return banqueta


def te_pokemons_vius(j):
    for nom in equips[j]:
        if vida[nom] > 0:
            return True
    return False


def escriure(text):
    # Afegeix un missatge al registre de baix (es veuen els últims 3)
    registre.append(text)
    label_registre.config(text="\n".join(registre[-3:]))


# ---------- Crear la pantalla ----------

def crear_boto_atac(panell, j, n, x, y):
    boto = tk.Button(panell, font=("Arial", 13, "bold"), fg="white", disabledforeground="#dfe5f0",
                     command=lambda: triar_atac(j, n))
    boto.place(x=x, y=y, width=270, height=85)
    return boto


def crear_boto_canvi(panell, j, n, x, y):
    boto = tk.Button(panell, font=("Arial", 14, "bold"), bg="#1b2740", fg="white", disabledforeground="gray",
                     command=lambda: triar_canvi(j, n))
    boto.place(x=x, y=y, width=270, height=45)
    return boto


def crear_panell(j, x, color):
    # Un panell és la meitat de la pantalla: un per cada jugador
    fons = "#101828"
    panell = tk.Frame(frame_combat, bg=fons, highlightbackground=color, highlightthickness=3)
    panell.place(x=x, y=100, width=600, height=600)

    tk.Label(panell, text="J" + str(j), font=("Arial", 22, "bold"), bg=fons, fg=color).place(x=15, y=10)

    lbl_nom[j] = tk.Label(panell, font=("Arial", 30, "bold"), bg=fons, fg="white")
    lbl_nom[j].place(x=15, y=50)

    lbl_tipus[j] = tk.Label(panell, font=("Arial", 12, "bold"), fg="white")
    lbl_tipus[j].place(x=20, y=110)

    lbl_ps[j] = tk.Label(panell, font=("Arial", 26, "bold"), bg=fons, fg="white")
    lbl_ps[j].place(x=15, y=145)

    barra_vida[j] = tk.Canvas(panell, width=300, height=18, bg="#2a3550", highlightthickness=0)
    barra_vida[j].place(x=20, y=205)

    lbl_foto[j] = tk.Label(panell, bg=fons)
    lbl_foto[j].place(x=360, y=15)

    lbl_missatge[j] = tk.Label(panell, font=("Arial", 14), bg="#1b2740", fg="white", anchor="w", padx=10)
    lbl_missatge[j].place(x=20, y=245, width=560, height=40)

    # 4 botons d'atac (2 files de 2)
    botons_atac[j] = []
    botons_atac[j].append(crear_boto_atac(panell, j, 0, 20, 300))
    botons_atac[j].append(crear_boto_atac(panell, j, 1, 305, 300))
    botons_atac[j].append(crear_boto_atac(panell, j, 2, 20, 400))
    botons_atac[j].append(crear_boto_atac(panell, j, 3, 305, 400))

    # 2 botons per canviar de Pokémon
    tk.Label(panell, text="BANQUETA", font=("Arial", 12, "bold"), bg=fons, fg="#a9b4c7").place(x=20, y=505)
    botons_canvi[j] = []
    botons_canvi[j].append(crear_boto_canvi(panell, j, 0, 20, 535))
    botons_canvi[j].append(crear_boto_canvi(panell, j, 1, 305, 535))


def obrir_combat():
    global frame_combat, label_torn_combat, label_registre, num_torn, fi_partida, registre

    frame_combat = tk.Frame(finestra_mare, bg="#0b1220")
    frame_combat.place(x=0, y=0, width=1300, height=800)

    # Preparem les dades: equips, vida, etc.
    equips[1] = pokemonj1
    equips[2] = pokemonj2
    for nom in pokemonj1 + pokemonj2:
        vida[nom] = buscar(nom)[1]          # [1] és la vida màxima
    actiu[1] = 0
    actiu[2] = 0
    accio[1] = None
    accio[2] = None
    forcat[1] = False
    forcat[2] = False
    num_torn = 1
    fi_partida = False
    registre = []

    # Part de dalt
    label_torn_combat = tk.Label(frame_combat, text="Torn 1", font=("Arial", 30, "bold"), bg="#0b1220", fg="#f2c14e")
    label_torn_combat.place(x=20, y=20)
    tk.Label(frame_combat, text="REGISTRE DEL COMBAT", font=("Arial", 18, "bold"), bg="#0b1220", fg="#f4f1ea").place(x=200, y=30)

    # Els dos panells i el VS al mig
    crear_panell(1, 20, "#e8553d")
    crear_panell(2, 680, "#3b8fe0")
    tk.Label(frame_combat, text="VS", font=("Arial", 28, "bold"), bg="#0b1220", fg="#f2c14e").place(x=650, y=400, anchor="center")

    # Registre de baix
    label_registre = tk.Label(frame_combat, font=("Arial", 12), bg="#101828", fg="white", justify="left", anchor="nw", padx=10, pady=4)
    label_registre.place(x=20, y=712, width=1260, height=78)

    finestra_mare.bind("<Key>", tecla_premuda)     # activem el teclat
    actualitzar_pantalla()
    escriure("Comença el combat! J1: Q W A S i Z X  ·  J2: I O K L i N M")


# ---------- Posar al dia el que es veu a la pantalla ----------

def actualitzar_pantalla():
    label_torn_combat.config(text="Torn " + str(num_torn))

    for j in (1, 2):
        nom = pokemon_actiu(j)
        dades = buscar(nom)       # [nom, vida, atac, atac.esp, defensa, defensa.esp, velocitat, tipus]
        vida_maxima = dades[1]
        tipus = dades[7]
        ps = vida[nom]

        # Nom, tipus i vida
        lbl_nom[j].config(text=nom)
        lbl_tipus[j].config(text=" " + tipus.upper() + " ", bg=colors_tipus[tipus])
        lbl_ps[j].config(text="PS " + str(ps) + " / " + str(vida_maxima))

        # Barra de vida (verda, groga o vermella)
        barra_vida[j].delete("all")
        ample = int(300 * ps / vida_maxima)
        color_barra = "#4caf6a"
        if ps < vida_maxima / 2:
            color_barra = "#f2c14e"
        if ps < vida_maxima / 5:
            color_barra = "#e8553d"
        barra_vida[j].create_rectangle(0, 0, ample, 18, fill=color_barra, width=0)

        # Foto: la fem més petita fins que fa 220 de gran o menys
        if nom not in fotos_combat:
            foto_gran = tk.PhotoImage(file=fotos_pokemon[nom])
            reduccio = 1
            while foto_gran.width() // reduccio > 220:
                reduccio = reduccio + 1
            fotos_combat[nom] = foto_gran.subsample(reduccio)
        lbl_foto[j].config(image=fotos_combat[nom], bg=colors_tipus[tipus])

        # Els 4 atacs del Pokémon
        atacs_pokemon = atacs_del_pokemon(nom)
        for n in range(4):
            nom_atac, tipus_atac, poder, categoria = atacs_pokemon[n]
            color_text = "white"
            if tipus_atac == "Normal":
                color_text = "black"
            botons_atac[j][n].config(
                text="[" + tecles_atac[j][n] + "]  " + nom_atac + "\n" + tipus_atac + " · Poder " + str(poder) + " · " + categoria,
                bg=colors_tipus[tipus_atac], fg=color_text)

        # Els 2 Pokémon de la banqueta
        banqueta = pokemons_banqueta(j)
        for n in range(2):
            nom_banqueta = banqueta[n]
            if vida[nom_banqueta] > 0:
                botons_canvi[j][n].config(text="[" + tecles_canvi[j][n] + "]  " + nom_banqueta + "  (" + str(vida[nom_banqueta]) + " PS)")
            else:
                botons_canvi[j][n].config(text="[" + tecles_canvi[j][n] + "]  " + nom_banqueta + "  (K.O.)")

    activar_botons()
    posar_missatges()


def activar_botons():
    # Decidim quins botons es poden prémer i quins no
    for j in (1, 2):
        # Atacs: només si no has triat ja res i ningú ha de canviar de Pokémon
        estat = "normal"
        if fi_partida or accio[j] != None or forcat[1] or forcat[2]:
            estat = "disabled"
        for boto in botons_atac[j]:
            boto.config(state=estat)

        # Banqueta
        banqueta = pokemons_banqueta(j)
        for n in range(2):
            pot_canviar = False
            if vida[banqueta[n]] > 0 and not fi_partida:
                if forcat[j]:
                    pot_canviar = True       # el meu Pokémon ha caigut: haig de triar-ne un
                elif not forcat[1] and not forcat[2] and accio[j] == None:
                    pot_canviar = True       # torn normal: puc canviar si encara no he triat
            if pot_canviar:
                botons_canvi[j][n].config(state="normal")
            else:
                botons_canvi[j][n].config(state="disabled")


def posar_missatges():
    # El missatge que surt a cada panell
    for j in (1, 2):
        nom = pokemon_actiu(j)
        if fi_partida:
            if te_pokemons_vius(j):
                text = "Has guanyat el combat!"
            else:
                text = "Has perdut el combat..."
        elif forcat[j]:
            text = nom + " ha caigut! Tria un altre Pokémon."
        elif forcat[altre(j)]:
            text = "Esperant que J" + str(altre(j)) + " triï un Pokémon..."
        elif accio[j] == None:
            text = "Què farà " + nom + "?"
        elif accio[j][0] == "atac":
            text = "Has triat " + accio[j][1][0] + ". Esperant a J" + str(altre(j)) + "..."
        else:
            text = "Has triat canviar a " + accio[j][1] + ". Esperant a J" + str(altre(j)) + "..."
        lbl_missatge[j].config(text=text)


# ---------- Quan un jugador prem una tecla ----------

def tecla_premuda(event):
    tecla = event.keysym.upper()        # la lletra premuda, en majúscula
    for j in (1, 2):
        for n in range(4):
            if tecla == tecles_atac[j][n]:
                prem_si_es_pot(botons_atac[j][n])
        for n in range(2):
            if tecla == tecles_canvi[j][n]:
                prem_si_es_pot(botons_canvi[j][n])


def prem_si_es_pot(boto):
    # Només es prem si el botó està actiu (així no es poden fer trampes)
    if str(boto.cget("state")) == "normal":
        boto.invoke()


# ---------- Quan un jugador prem un botó ----------

def triar_atac(j, n):
    # El jugador j ha premut l'atac número n
    accio[j] = ("atac", atacs_del_pokemon(pokemon_actiu(j))[n])
    actualitzar_pantalla()
    mirar_si_han_triat_tots_dos()


def triar_canvi(j, n):
    # El jugador j ha premut el Pokémon número n de la banqueta
    nou_pokemon = pokemons_banqueta(j)[n]

    if forcat[j]:
        # El seu Pokémon havia caigut: el canvi es fa ara mateix i comença un torn nou
        actiu[j] = equips[j].index(nou_pokemon)
        forcat[j] = False
        escriure("J" + str(j) + " treu a " + nou_pokemon + "!")
        nou_torn()
    else:
        # Canvi normal: es farà quan els dos hagin triat
        accio[j] = ("canvi", nou_pokemon)
        actualitzar_pantalla()
        mirar_si_han_triat_tots_dos()


def mirar_si_han_triat_tots_dos():
    if accio[1] != None and accio[2] != None:
        jugar_torn()


# ---------- El torn ----------

def jugar_torn():
    # 1) Primer es fan els canvis de Pokémon
    for j in (1, 2):
        if accio[j][0] == "canvi":
            actiu[j] = equips[j].index(accio[j][1])
            escriure("J" + str(j) + " canvia a " + accio[j][1] + "!")

    # 2) Després els atacs. Ataca primer qui té més velocitat
    ordre = [1, 2]
    velocitat1 = buscar(pokemon_actiu(1))[6]
    velocitat2 = buscar(pokemon_actiu(2))[6]
    if velocitat2 > velocitat1:
        ordre = [2, 1]
    for j in ordre:
        if accio[j][0] == "atac":
            fer_atac(j)

    # 3) Esborrem el que s'havia triat
    accio[1] = None
    accio[2] = None

    # 4) Mirem si algun jugador s'ha quedat sense Pokémon vius
    for j in (1, 2):
        if not te_pokemons_vius(j):
            acabar(altre(j))
            return

    # 5) Si algun Pokémon ha caigut, el seu jugador n'ha de triar un altre
    for j in (1, 2):
        if vida[pokemon_actiu(j)] <= 0:
            forcat[j] = True

    if forcat[1] or forcat[2]:
        actualitzar_pantalla()
    else:
        nou_torn()


def fer_atac(j):
    atacant = pokemon_actiu(j)
    defensor = pokemon_actiu(altre(j))

    if vida[atacant] <= 0:
        return                      # ha caigut abans de poder atacar

    atac = accio[j][1]              # [nom, tipus, poder, categoria]
    dany, mult = calcular_dany(atacant, atac, defensor)

    vida[defensor] = vida[defensor] - dany
    if vida[defensor] < 0:
        vida[defensor] = 0

    text = atacant + " usa " + atac[0] + " i fa " + str(dany) + " de mal a " + defensor + "."
    if mult == 2:
        text = text + " És molt eficaç!"
    if mult == 0.5:
        text = text + " No és gaire eficaç..."
    escriure(text)

    if vida[defensor] == 0:
        escriure(defensor + " ha caigut!")


def nou_torn():
    global num_torn
    num_torn = num_torn + 1
    accio[1] = None
    accio[2] = None
    actualitzar_pantalla()


def acabar(guanyador):
    global fi_partida
    fi_partida = True
    finestra_mare.unbind("<Key>")                  # ja no cal el teclat
    escriure("Guanya el jugador " + str(guanyador) + "!")
    actualitzar_pantalla()
    boto_final = tk.Button(frame_combat, text="Sortir", font=("Arial", 25, "bold"), command=sortir)
    boto_final.place(x=1150, y=20)


# Evitem que la finestra es pugui redimensionar si la imatge té una mida fixa

finestra_mare.resizable(False, False)

# 3. Creem un Canvas que ocupi tota la finestra
canvas = tk.Canvas(finestra_mare, width=1300, height=800, bg="darkblue")
canvas.pack(fill="both", expand=True)

foto = tk.PhotoImage(file="pokemon/Togedemaru.png")
canvas.create_image(450, 400, image=foto)


boto_com = tk.Button(
    finestra_mare,
    text="Començar",
    font=("Arial", 40, "bold"),
    bg="DarkBlue",
    fg="yellow",
    command=obrir_seleccio
)

canvas.create_window(1000, 250, window=boto_com)

boto_ins = tk.Button(
    finestra_mare,
    text="Instruccions",
    font=("Arial", 40, "bold"),
    bg="DarkBlue",
    fg="yellow",
    command=obrir_instruccions
)  

canvas.create_window(1000, 400, window=boto_ins)

boto_sort = tk.Button(
    finestra_mare,
    text="Sortir",
    font=("Arial", 40, "bold"),
    bg="DarkBlue",
    fg="yellow",
    command=sortir
)

canvas.create_window(1000, 550, window=boto_sort)

nom_jugador = ""

def registrar():
    nom = entrada_usuari.get()
    contra = entrada_contra.get()
    if nom == "" or contra == "":
        label_missatge.config(text="Omple tots els camps", fg="red")
        return
    try:
        if api_register(app, nom, contra):
            label_missatge.config(text="Usuari creat! Ara pots entrar", fg="lightgreen")
        else:
            label_missatge.config(text="No s'ha pogut crear (potser ja existeix)", fg="red")
    except Exception:
        label_missatge.config(text="Error de connexió", fg="red")

def entrar():
    global nom_jugador
    nom = entrada_usuari.get()
    contra = entrada_contra.get()
    try:
        if api_login(app, nom, contra):
            nom_jugador = nom
            frame_login.destroy()
            mostrar_usuari()
        else:
            label_missatge.config(text="Usuari o contrasenya incorrectes", fg="red")
    except Exception:
        label_missatge.config(text="Error de connexió", fg="red")
def mostrar_usuari():
    global nom_jugador
    label_user.config(text=nom_jugador)

# Pantalla de login (tapa el menú)
frame_login = tk.Frame(finestra_mare, bg="darkblue")
frame_login.place(x=0, y=0, width=1300, height=800)

tk.Label(frame_login, text="Inicia sessió", font=("Arial", 40, "bold"), bg="darkblue", fg="yellow").place(x=450, y=120)

tk.Label(frame_login, text="Usuari:", font=("Arial", 25), bg="darkblue", fg="white").place(x=350, y=270)
entrada_usuari = tk.Entry(frame_login, font=("Arial", 25))
entrada_usuari.place(x=550, y=270)

tk.Label(frame_login, text="Contrasenya:", font=("Arial", 25), bg="darkblue", fg="white").place(x=290, y=350)
entrada_contra = tk.Entry(frame_login, font=("Arial", 25), show="*")
entrada_contra.place(x=550, y=350)

tk.Button(frame_login, text="Entrar", font=("Arial", 25, "bold"), command=entrar).place(x=450, y=450)
tk.Button(frame_login, text="Registrar", font=("Arial", 25, "bold"), command=registrar).place(x=600, y=450)

label_missatge = tk.Label(frame_login, text="", font=("Arial", 20, "bold"), bg="darkblue")
label_missatge.place(x=450, y=550)

label_user = tk.Label(finestra_mare, text=(nom_jugador), font=("Arial", 30, "bold"), bg="darkblue", fg="yellow")
label_user.place(x=900, y=100)

finestra_mare.mainloop()