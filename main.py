# Flatland
# Copyright (c) 2026 Linus Berg
# Licensed under the MIT License. See LICENSE file for details.
# Version 1.0

import random
import json

class ruta:
    def __init__(r):
        r.kordinat = []
        r.öppet = None#Säger om du får gå igenom en ruta eller inte


class player: #Klass för spelaren och målet
    def __init__(p):
        p.kordinat = []


def kordinatSkapare(kordinat, nummer):#Ger en ruta en position
    for i in range(0, d):#Deklarerar rutans leds(led är t.ex ett x led. Fast i detta spel så finns det inte ett x led men det finns ett 0 led)
        kordinat = kordinat + [0]
    for i in range(0, d):#Ger rutans position rätt värde
        kordinat[d-i-1] = (nummer-1)//s**(d-i-1)
        nummer = nummer - s**(d-i-1)*kordinat[d-i-1]
    return kordinat


def plusdimesion(k):#Lägger till en dimension
    p.kordinat = p.kordinat + [0]
    goal.kordinat = goal.kordinat + [0]
    for i in range(0, len(k)):#Ger nuvarande rutor ett nytt led
        k[i].kordinat = k[i].kordinat + [0]
    for i in range(len(k), s**d):
        k = k + [ruta()]
        bInt = random.randint(1,10)
        if bInt > hard:#Anger om du kan gå igenom en ruta eller ej
            k[len(k)-1].öppet = True
        else:
            k[len(k)-1].öppet = False
        k[len(k)-1].kordinat = kordinatSkapare(k[len(k)-1].kordinat, len(k))#Ger alla nya rutor en position
    return k


def kordinatTillNummer(k):#Gör om en rutas position till dens nummer i listan
    n = 0
    for i in range(0, d):
        if k[i] < 0 or k[i] >= s:
            return None
        n = n + k[i]*s**i
    return n


def brevid(k):#Anger hur många öppna rutor är brevid en ruta. (Räknar bara med rutor som du inte ser)
    b = 0
    for i in range(d):
        if i != xR and i != yR:
            b = b + 2
            k[i] = k[i] - 1
            try:
                if rutaL[kordinatTillNummer(k)].öppet == False:
                    b = b - 1
            except:
                b = b - 1
            k[i] = k[i] + 2
            try:
                if rutaL[kordinatTillNummer(k)].öppet == False:
                    b = b - 1
            except:
                b = b - 1
            k[i] = k[i] - 1
    if b == 0:
        return ' '
    elif b > 9:
        return '+'
    else:
        return str(b)


def g(f):#Vissar labyrinten
    grafik = []
    for i in range(d):#alla rutor som ska vissas
        if d == xR or d == yR:
            grafik = grafik + [0]
        else:
            grafik = grafik + [p.kordinat[i]]
    for y in range(s):
        radString = ''
        for x in range(s):#kollar vilken typ av ruta den är
            grafik[yR] = y
            grafik[xR] = x
            if grafik == p.kordinat:
                radString = radString + '[P] '
            elif grafik == goal.kordinat:
                radString = radString + '[G] '
            elif rutaL[kordinatTillNummer(grafik)].öppet == True:
                radString = radString + '[' + brevid(rutaL[kordinatTillNummer(grafik)].kordinat.copy()) + '] '
            else:
                radString = radString + '[X] '
        output(radString)
    if f == True:
        output('WASD for movment.')
        output('Q and Z for x rotation. Q increase x and Z decrease x.')
        output('E and C for y rotation. E increase y and C decrease y.')
        output('You can also change rotation by writing x=n or y=n.')
        output('+ to add dimensions.')
        output('T to show the controls.')
        output('Quit to give up.')
        f = False
    output('x:', xR)
    output('y:', yR)
    output('Your position', p.kordinat)
    output('Goal position', goal.kordinat)
    aRuta = brevid(rutaL[kordinatTillNummer(p.kordinat)].kordinat.copy())
    if aRuta !=' ' and aRuta!= '+':
        output('Adjacent unseen open squares = ' + aRuta + '.')
    elif aRuta == '+':
        output('Adjacent unseen open squares > 9.')
    else:
        output('Adjacent unseen open squares = 0.')
    return f


# ---------------------------------------------------------------------------
# Browser bridge
#
# The original game used input()/print() directly, which blocks on a real
# console and cannot run in a browser tab. Below, questionInt/questionString
# and the main game loop are rewritten as *generators*: instead of calling
# input(), they `yield` the prompt text and pause; the browser sends the
# player's next command back in via .send(). print() is replaced with
# output(), which appends to a buffer that JS reads after each step.
# All of the actual game logic/rules below is unchanged from the original.
# ---------------------------------------------------------------------------

OUTPUT_BUFFER = []

def output(*args):
    OUTPUT_BUFFER.append(' '.join(str(a) for a in args))


def questionInt_gen(fråga, minst, störst):#Frågar efter en int
    svar = minst - 1
    fel = ''
    dW = True
    while svar < minst or dW:
        raw = yield (fel + fråga)
        try:
            svar = int(str.strip(raw))
            fel = 'You wrote a too little or too big nummber.'
            if störst == None:
                dW = False
            elif svar > störst:
                dW = True
            else:
                dW = False
        except:
            fel = 'You must write down a integer. '
    return svar


def questionString_gen(fråga, svarLista):#Frågar efter en string
    svar = None
    fel = ''
    while svar == None:
        raw = yield (fel + fråga)
        svarString = str.strip(str.lower(raw))
        for i in range(len(svarLista)):
            if svarString == svarLista[i] or svarString == svarLista[i][0]:
                svar = svarLista[i]
        if svar == None:
            fel = 'You must write down ' + svarLista[0]
            for ii in range(len(svarLista) - 2):
                i = ii+1
                fel = fel + ', ' + svarLista[i]
        if len(svarLista) == 1:
            output('.')
        else:
            fel = fel + ' or ' + svarLista[len(svarLista) - 1] + '. '
    return svar


PENDING_SCORE = None

def game_gen():#Kör spelet
    global d, sd, s, hard, rutaL, p, goal, xR, yR, PENDING_SCORE
    hg = None
    while True:
        steg = 0#Antal steg du har gått
        rota = 0#Antal gånger du har roterat din vy
        cheat = False#Antal gånger du har fuskat
        swap = 0
        change = 0
        teleport = 0
        d = 0#Antal dimensioner
        sd = 2#Antal start dimensioner
        s = 5#Storleken på labyrinten
        hard = 5#Svårighetsgraden
        rutaL = []#Listan för rutor
        p = player()#Spelaren
        goal = player()#Målet
        xR = 0#x rotationen
        yR = 1#y rotationen
        setting = yield from questionString_gen('Default or custom settings? ', ['custom', 'default'])
        if setting == 'custom':
            sd = yield from questionInt_gen('How many starting dimensions do you want?(min = 2) ', 2, None)
            s = yield from questionInt_gen('How large do you want the board to be?(min = 2) ', 2, None)
            hard = yield from questionInt_gen('How difficult do you want it to be?(min = 0 and max = 10) ', 0, 10)
        else:
            svarHard = yield from questionString_gen('How difficult do you want it to be? Eazy, medium or hard. ', ['eazy', 'medium', 'hard'])
            if svarHard == 'eazy':
                sd = 2
                s = 4
                hard = 3
            elif svarHard == 'hard':
                sd = 3
                s = 6
                hard = 6
        for i in range(sd):#Gör startdimesionerna
            d = d + 1
            rutaL = plusdimesion(rutaL)
        rutaL[0].öppet = True
        rutaL[len(rutaL)-1].öppet = True
        for i in range(d):#Placerar målet
            goal.kordinat[i] = s-1
        first = True
        won = True
        while p.kordinat != goal.kordinat:#Vissar kontrolerna, rotationerna, din position och målets position
            first = g(first)
            raw = yield 'Action: '
            val = str.strip(str.lower(raw))
            val2 = val.replace(' ', '')
            if val == 'w':#Går ett steg up
                test = p.kordinat.copy()
                test[yR] = test[yR] - 1
                try:
                    if p.kordinat[yR] > 0 and rutaL[kordinatTillNummer(test)].öppet == True:
                        p.kordinat[yR] = p.kordinat[yR] - 1
                        steg = steg + 1
                    else:
                        output('You were unable to move there.')
                except:
                    output('You were unable to move there.')
            elif val == 's':#Går ett steg ner
                test = p.kordinat.copy()
                test[yR] = test[yR] + 1
                try:
                    if p.kordinat[yR] < s-1  and rutaL[kordinatTillNummer(test)].öppet == True:
                        p.kordinat[yR] = p.kordinat[yR] + 1
                        steg = steg + 1
                    else:
                        output('You were unable to move there.')
                except:
                    output('You were unable to move there.')
            elif val == 'a':#Går ett steg vänster
                test = p.kordinat.copy()
                test[xR] = test[xR] +-1
                try:
                    if p.kordinat[xR] > 0 and rutaL[kordinatTillNummer(test)].öppet == True:
                        p.kordinat[xR] = p.kordinat[xR] - 1
                        steg = steg + 1
                    else:
                        output('You were unable to move there.')
                except:
                    output('You were unable to move there.')
            elif val == 'd':#Går ett steg höger
                test = p.kordinat.copy()
                test[xR] = test[xR] + 1
                try:
                    if p.kordinat[xR] < s-1 and rutaL[kordinatTillNummer(test)].öppet == True:
                        p.kordinat[xR] = p.kordinat[xR] + 1
                        steg = steg + 1
                    else:
                        output('You were unable to move there.')
                except:
                    output('You were unable to move there.')
            elif val == 'q':#xR + 1
                rota = rota + 1
                pxR = xR
                xR = xR + 1
                if xR > d-1:
                    xR = 0
                if xR == yR:
                    yR = pxR
                    rota = rota - 1
            elif val == 'z':#xR -1
                rota = rota + 1
                pxR = xR
                xR = xR - 1
                if xR < 0:
                    xR = d-1
                if xR == yR:
                    yR = pxR
                    rota = rota - 1
            elif val == 'e':#yR + 1
                rota = rota + 1
                pyR = yR
                yR = yR + 1
                if yR > d-1:
                    yR = 0
                if xR == yR:
                    xR = pyR
                    rota = rota - 1
            elif val == 'c':#yR - 1
                rota = rota + 1
                pyR = yR
                yR = yR - 1
                if yR < 0:
                    yR = d-1
                if xR == yR:
                    xR = pyR
                    rota = rota - 1
            elif val2[:2] == 'x=' or val2[:2] == 'y=':#Ändrar rotationen på ett efektivare sätt
                changeR = True
                try:
                    cR = int(val2[2:])
                except:
                    changeR = False
                    output('You must write a int after x= or y=.')
                if changeR and cR >= 0 and cR < d:
                    rota = rota + 1
                    if val2[0] == 'x':
                        pxR = xR
                        xR = cR
                        if xR == yR:
                            yR = pxR
                            rota = rota - 1
                    else:
                        pyR = yR
                        yR = cR
                        if xR == yR:
                            xR = pyR
                            rota = rota - 1
                elif changeR:
                    output('The dimesion', cR, 'does not exist.')
            elif val == '+':#lägger till en dimesion
                d = d + 1
                rutaL = plusdimesion(rutaL)
            elif val == 't':#Vissar kontrolerna
                first = True
            elif val == 'quit':#För att ge up
                won = False
                break
            elif val[:5] == 'cheat':
                cheat = True
                if val[5:] == '.swap':#byter plats på målet och spelaren
                    swap = swap + 1
                    x = p.kordinat.copy()
                    p.kordinat = goal.kordinat.copy()
                    goal.kordinat = x
                elif val[5:12] == '.change':#gör en ruta öppen
                    change = change + 1
                    if val[12:14] == '.w':
                        try:
                            tp = p.kordinat.copy()
                            tp[yR] = tp[yR] - 1
                            rutaL[kordinatTillNummer(tp)].öppet = True
                        except:
                            change = change - 1
                    elif val[12:14] == '.s':
                        try:
                            tp = p.kordinat.copy()
                            tp[yR] = tp[yR] + 1
                            rutaL[kordinatTillNummer(tp)].öppet = True
                        except:
                            change = change - 1
                    elif val[12:14] == '.a':
                        try:
                            tp = p.kordinat.copy()
                            tp[xR] = tp[xR] - 1
                            rutaL[kordinatTillNummer(tp)].öppet = True
                        except:
                            change = change - 1
                    elif val[12:14] == '.d':
                        try:
                            tp = p.kordinat.copy()
                            tp[xR] = tp[xR] + 1
                            rutaL[kordinatTillNummer(tp)].öppet = True
                        except:
                            change = change - 1
                elif val[5:15] == '.teleport[':#teleporterar spelaren någonstans
                    teleport = teleport + 1
                    stage = 0
                    tp = ['', '']
                    for ii in range(len(val)-15):
                        i = ii + 15
                        try:
                            test = int(val[i])
                            if stage == 0:
                                tp[0] = tp[0] + str(test)
                            elif stage == 2:
                                tp[1] = tp[1] + str(test)
                        except:
                            if stage == 0 and val[i] == ',':
                                stage = stage + 1
                            elif stage == 1 and val[i] == ' ':
                                stage = stage + 1
                            elif stage == 2 and val[i] == ']':
                                stage = stage + 1
                            else:
                                stage = 4
                    tp[0] = int(tp[0])
                    tp[1] = int(tp[1])
                    if tp[0] >= 0 and tp[0] < s and tp[1] >= 0 and tp[1] < s and stage == 3:
                        p.kordinat[xR] = tp[0]
                        p.kordinat[yR] = tp[1]
                    else:
                        teleport = teleport - 1
            else:
                output('The action', val, 'does not exist.')
        g(first)
        if won:
            output('You won.')#Säger hur många steg du har gått och hur många gånger du har roterat din vy
            output('You moved', steg, 'steps')
            output('and you rotated your view', rota, 'times.')
            if(cheat):
                output('You cheated.')
                output('You teleported', teleport, 'times,')
                output('you changed the board', change, 'times and')
                output('you swaped your position with the goal', swap, 'times.')
            score = (s-1)*sd+sd-2
            score = int((score*hard**2 - steg - rota - swap - change*100*s - teleport*10000*s**sd)/score*25/6)
            output('Your score is', str(score) + '/333.')
            youHg = False
            pHg = hg
            if hg == None:
                hg = score
                youHg = True
            elif score > hg:
                hg = score
                youHg = True
            if youHg and pHg != None:
                output('You changed the highscore to', str(hg) + '/333. The former highscore was', str(pHg) + '/333.')
            elif pHg != None:
                output('The highscore is', str(hg)+ '/333.')
            if not cheat:
                PENDING_SCORE = score
        again = yield from questionString_gen('Do you want to play again? Yes or no. ', ['yes', 'no'])
        if again != 'yes':
            break
    return hg


# ---------------------------------------------------------------------------
# Functions called directly from JS (game.js)
# ---------------------------------------------------------------------------

_session = None

def _pack(prompt, ended):
    text = '\n'.join(OUTPUT_BUFFER)
    return json.dumps({
        'output': text,
        'prompt': prompt,
        'ended': ended,
        'score': PENDING_SCORE,
    })

def start_session():
    global _session, OUTPUT_BUFFER, PENDING_SCORE
    OUTPUT_BUFFER = []
    PENDING_SCORE = None
    _session = game_gen()
    try:
        prompt = next(_session)
        return _pack(prompt, False)
    except StopIteration:
        return _pack(None, True)

def send_command(cmd):
    global _session, OUTPUT_BUFFER, PENDING_SCORE
    OUTPUT_BUFFER = []
    PENDING_SCORE = None
    try:
        prompt = _session.send(cmd)
        return _pack(prompt, False)
    except StopIteration:
        return _pack(None, True)
