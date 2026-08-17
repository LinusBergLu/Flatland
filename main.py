# Flatland
# Copyright (c) 2026 Linus Berg
# Licensed under the MIT License. See LICENSE file for details.
# Version 1.1

import random
import io
import sys
import json


class ruta:
    def __init__(r):
        r.kordinat = []
        r.öppet = None  # Säger om du får gå igenom en ruta eller inte


class player:  # Klass för spelaren och målet
    def __init__(p):
        p.kordinat = []


class moves:
    def __init__(m):
        m.steg = 0
        m.x = 0
        m.y = [1]


def kordinatSkapare(kordinat):  # Ger en ruta en position
    w = 0
    for i in range(0, d):
        if(len(rutaL) > 0):
            kordinat = kordinat + [rutaL[len(rutaL)-1].kordinat[i]]
        else:
            kordinat = kordinat + [0]
            w = -1
    while w >= 0:
        kordinat[w] = kordinat[w] + 1
        if kordinat[w] >= s:
            kordinat[w] = 0
            w = w + 1
        else:
            w = - 1
    return kordinat


def plusdimesion(RM):  # Lägger till en dimension
    global rutaL
    p.kordinat = p.kordinat + [0]
    goal.kordinat = goal.kordinat + [0]
    for i in range(0, len(rutaL)):
        rutaL[i].kordinat = rutaL[i].kordinat + [0]
    for i in range(len(rutaL), s**d):
        a = kordinatSkapare(list())
        rutaL = rutaL + [ruta()]
        rutaL[len(rutaL)-1].kordinat = a
        if RM:
            bInt = random.randint(1, 10)
            if bInt > hard:
                rutaL[len(rutaL)-1].öppet = True
            else:
                rutaL[len(rutaL)-1].öppet = False


def kordinatTillNummer(k):
    n = 0
    for i in range(0, d):
        if k[i] < 0 or k[i] >= s:
            return None
        n = n + k[i]*s**i
    return n


def brevid(k):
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


def vägWhile(RM, add):
    if RM == False:
        return None
    global pathL
    global pathStegL
    if add:
        for i in range(len(pathL)):
            pathL[i].append(0)
    pathL2 = pathL.copy()
    while len(pathL2) > 0:
        pathL3 = []
        for i in pathL2:
            FVW = pathL.index(i)
            if pathL[FVW] != goal.kordinat:
                väg(pathL[FVW], pathStegL[FVW].steg, pathStegL[FVW].x, pathStegL[FVW].y, pathL3)
        pathL2 = pathL3.copy()
    try:
        pathGoalI = pathL.index(goal.kordinat)
        scoreReturn = pathStegL[pathGoalI].steg
        print('Least amount of actions from beginning to end =', scoreReturn)
    except:
        scoreReturn = None
        print('There is no path to the end.')
    print('Amount of squares checked =', len(pathL))
    return scoreReturn


def väg(k, steg, x, y, pathL3):
    global pathL
    global pathStegL
    for i in range(d):
        stegfor = 0
        if x == i:
            xfor = x
            yfor = y.copy()
        elif i in y:
            xfor = i
            yfor = [x]
        else:
            xfor = i
            yfor = y.copy() + [x]
            stegfor = 1
        if k[i] < s-1:
            k1 = k.copy()
            k1[i] = k1[i] + 1
            if(rutaL[kordinatTillNummer(k1)].öppet):
                if k1 in pathL:
                    k1i = pathL.index(k1)
                    if steg + stegfor + 1 < pathStegL[k1i].steg:
                        pathStegL[k1i].steg = steg + stegfor + 1
                        pathStegL[k1i].x = xfor
                        pathStegL[k1i].y = yfor
                        if pathL[k1i] != goal.kordinat:
                            pathL3.append(pathL[k1i])
                else:
                    pathL.append(k1.copy())
                    pathStegL.append(moves())
                    k1i = len(pathL) - 1
                    pathStegL[k1i].steg = steg + stegfor + 1
                    pathStegL[k1i].x = xfor
                    pathStegL[k1i].y = yfor
                    if pathL[k1i] != goal.kordinat:
                        pathL3.append(pathL[k1i])
        if k[i] > 0:
            k2 = k.copy()
            k2[i] = k2[i] - 1
            if(rutaL[kordinatTillNummer(k2)].öppet):
                if k2 in pathL:
                    k2i = pathL.index(k2)
                    if stegfor + steg + 1 < pathStegL[k2i].steg:
                        pathStegL[k2i].steg = steg + stegfor + 1
                        pathStegL[k2i].x = xfor
                        pathStegL[k2i].y = yfor
                        if pathL[k2i] != goal.kordinat:
                            pathL3.append(pathL[k2i])
                else:
                    pathL.append(k2.copy())
                    pathStegL.append(moves())
                    k2i = len(pathL) - 1
                    pathStegL[k2i].steg = steg + stegfor + 1
                    pathStegL[k2i].x = xfor
                    pathStegL[k2i].y = yfor
                    if pathL[k2i] != goal.kordinat:
                            pathL3.append(pathL[k2i])


def g(f):  # Visar labyrinten
    grafik = []
    for i in range(d):
        if d == xR or d == yR:
            grafik = grafik + [0]
        else:
            grafik = grafik + [p.kordinat[i]]
    for y in range(s):
        radString = ''
        for x in range(s):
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
        print(radString)
    if f == True:
        print('WASD for movment.')
        print('Q and Z for x rotation. Q increase x and Z decrease x.')
        print('E and C for y rotation. E increase y and C decrease y.')
        print('You can also change rotation by writing x=n or y=n.')
        print('+ to add dimensions.')
        print('T to show the controls.')
        print('Quit to give up.')
        f = False
    print('x:', xR)
    print('y:', yR)
    print('Your position', p.kordinat)
    print('Goal position', goal.kordinat)
    aRuta = brevid(rutaL[kordinatTillNummer(p.kordinat)].kordinat.copy())
    if aRuta == '+':
        print('Adjacent unseen open squares > 9.')
    elif aRuta == ' ':
        print('Adjacent unseen open squares = 0.')
    else:
        print('Adjacent unseen open squares = ' + aRuta + '.')
    return f


# --- Below: former questionInt/questionString, now generators that yield ---
# --- a prompt string instead of calling input() directly. ---

def questionInt_gen(fråga, minst, störst):
    fel = ''
    dWm = True
    dWs = True
    svar = None
    while dWm or dWs:
        try:
            raw = yield (fel + fråga)
            svar = int(str.strip(raw))
            if minst == None:
                dWm = False
            elif svar < minst:
                dWm = True
                fel = 'You wrote a too little nummber. '
            else:
                dWm = False
            if störst == None:
                dWs = False
            elif svar > störst:
                dWs = True
                fel = 'You wrote a too big nummber. '
            else:
                dWs = False
        except:
            fel = 'You must write down a integer. '
    return svar


def questionString_gen(fråga, svarLista):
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
            print('.')
        else:
            fel = fel + ' or ' + svarLista[len(svarLista) - 1] + '. '
    return svar


def game_gen(hg):  # Kör spelet - now a generator instead of a blocking function
    steg = 0
    rota = 0
    cheat = False
    swap = 0
    change = 0
    teleport = 0
    global d
    d = 0
    global sd
    sd = 2
    global s
    s = 5
    global hard
    hard = 5
    global rutaL
    rutaL = []
    global p
    p = player()
    global goal
    goal = player()
    global xR
    xR = 0
    global yR
    yR = 1
    global _pending_score

    if (yield from questionString_gen('Default or custom settings? ', ['custom', 'default'])) == 'custom':
        if (yield from questionString_gen('Random or custom map? ', ['random', 'custom'])) == 'random':
            randomMap = True
        else:
            randomMap = False
        sd = yield from questionInt_gen('How many starting dimensions do you want?(min = 2) ', 2, None)
        s = yield from questionInt_gen('How large do you want the board to be?(min = 2) ', 2, None)
        hard = yield from questionInt_gen('How difficult do you want it to be?(min = 0 and max = 10) ', 0, 10)
    else:
        randomMap = True
        svarHard = yield from questionString_gen('How difficult do you want it to be? Eazy, medium or hard. ', ['eazy', 'medium', 'hard'])
        if svarHard == 'eazy':
            sd = 2
            s = 4
            hard = 3
        elif svarHard == 'hard':
            sd = 3
            s = 6
            hard = 6
    for i in range(sd):
        d = d + 1
        plusdimesion(randomMap)
    if randomMap == False:
        print("Write p for the player's starting position, g for the goal's starting position, o for a square to be open and x for a square to be closed.")
        fastSvar = yield from questionString_gen('Do you wanna do it the slow(recommended) way or the fast way? ', ['slow', 'fast'])
        if fastSvar == 'slow':
            for i in range(len(rutaL)):
                setSquare = yield from questionString_gen(str(rutaL[i].kordinat) + ': ', ['p', 'g', 'o', 'x'])
                if setSquare == 'p':
                    rutaL[i].öppet = True
                    p.kordinat = rutaL[i].kordinat.copy()
                elif setSquare == 'g':
                    rutaL[i].öppet = True
                    goal.kordinat = rutaL[i].kordinat.copy()
                elif setSquare == 'o':
                    rutaL[i].öppet = True
                else:
                    rutaL[i].öppet = False
        else:
            setMap = True
            seedFel = ''
            while setMap:
                raw = yield (seedFel + 'Write down ' + str(len(rutaL)) + ' letters in a row. ')
                seed = raw.lower().replace(' ', '')
                if len(seed) != len(rutaL):
                    seedFel = 'Your string has the wrong size. '
                elif len(seed) != seed.count('p') + seed.count('g') + seed.count('o') + seed.count('x'):
                    seedFel = 'Write only p, g, o or x. '
                else:
                    setMap = False
                    for i in range(len(seed)):
                        if seed[i] == 'p':
                            rutaL[i].öppet = True
                            p.kordinat = rutaL[i].kordinat.copy()
                        elif seed[i] == 'g':
                            rutaL[i].öppet = True
                            goal.kordinat = rutaL[i].kordinat.copy()
                        elif seed[i] == 'o':
                            rutaL[i].öppet = True
                        else:
                            rutaL[i].öppet = False
    else:
        rutaL[0].öppet = True
        rutaL[len(rutaL)-1].öppet = True
        for i in range(d):
            goal.kordinat[i] = s-1
    first = True
    won = True
    global pathL
    pathL = [p.kordinat.copy()]
    global pathStegL
    pathStegL = [moves()]
    pathScore = vägWhile(randomMap, False)
    while p.kordinat != goal.kordinat:
        first = g(first)
        raw = yield 'Action: '
        val = raw.strip().lower()
        val2 = val.replace(' ', '')
        if val == 'w':
            test = p.kordinat.copy()
            test[yR] = test[yR] - 1
            try:
                if p.kordinat[yR] > 0 and rutaL[kordinatTillNummer(test)].öppet == True:
                    p.kordinat[yR] = p.kordinat[yR] - 1
                    steg = steg + 1
                else:
                    print('You were unable to move there.')
            except:
                print('You were unable to move there.')
        elif val == 's':
            test = p.kordinat.copy()
            test[yR] = test[yR] + 1
            try:
                if p.kordinat[yR] < s-1 and rutaL[kordinatTillNummer(test)].öppet == True:
                    p.kordinat[yR] = p.kordinat[yR] + 1
                    steg = steg + 1
                else:
                    print('You were unable to move there.')
            except:
                print('You were unable to move there.')
        elif val == 'a':
            test = p.kordinat.copy()
            test[xR] = test[xR] + -1
            try:
                if p.kordinat[xR] > 0 and rutaL[kordinatTillNummer(test)].öppet == True:
                    p.kordinat[xR] = p.kordinat[xR] - 1
                    steg = steg + 1
                else:
                    print('You were unable to move there.')
            except:
                print('You were unable to move there.')
        elif val == 'd':
            test = p.kordinat.copy()
            test[xR] = test[xR] + 1
            try:
                if p.kordinat[xR] < s-1 and rutaL[kordinatTillNummer(test)].öppet == True:
                    p.kordinat[xR] = p.kordinat[xR] + 1
                    steg = steg + 1
                else:
                    print('You were unable to move there.')
            except:
                print('You were unable to move there.')
        elif val == 'q':
            rota = rota + 1
            pxR = xR
            xR = xR + 1
            if xR > d-1:
                xR = 0
            if xR == yR:
                yR = pxR
                rota = rota - 1
        elif val == 'z':
            rota = rota + 1
            pxR = xR
            xR = xR - 1
            if xR < 0:
                xR = d-1
            if xR == yR:
                yR = pxR
                rota = rota - 1
        elif val == 'e':
            rota = rota + 1
            pyR = yR
            yR = yR + 1
            if yR > d-1:
                yR = 0
            if xR == yR:
                xR = pyR
                rota = rota - 1
        elif val == 'c':
            rota = rota + 1
            pyR = yR
            yR = yR - 1
            if yR < 0:
                yR = d-1
            if xR == yR:
                xR = pyR
                rota = rota - 1
        elif val2[:2] == 'x=' or val2[:2] == 'y=':
            changeR = True
            try:
                cR = int(val2[2:])
            except:
                changeR = False
                print('You must write a int after x= or y=.')
            if changeR and cR >= 0 and cR < d:
                rota = rota + 1
                if val2[0] == 'x':
                    if xR == cR:
                        rota = rota - 1
                    else:
                        pxR = xR
                        xR = cR
                        if xR == yR:
                            yR = pxR
                            rota = rota - 1
                else:
                    if yR == cR:
                        rota = rota - 1
                    else:
                        pyR = yR
                        yR = cR
                        if xR == yR:
                            xR = pyR
                            rota = rota - 1
            elif changeR:
                print('The dimesion', cR, 'does not exist.')
        elif val == '+':
            d = d + 1
            plusdimesion(True)
            if pathScore == None:
                pathScore = vägWhile(randomMap, True)
        elif val == 't':
            first = True
        elif val == 'quit':
            won = False
            break
        elif val[:5] == 'cheat':
            cheat = True
            if val[5:] == '.swap':
                swap = swap + 1
                x = p.kordinat.copy()
                p.kordinat = goal.kordinat.copy()
                goal.kordinat = x
            elif val[5:12] == '.change':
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
            elif val[5:15] == '.teleport[':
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
            print('The action', val, 'does not exist.')
    g(first)
    if won and randomMap:
        score = (s-1)*sd+sd-2
        if pathScore != None:
            score = pathScore
        print('You won.')
        print('You moved', steg, 'steps')
        print('and you rotated your view', rota, 'times.')
        if pathScore != None:
            print('The least amount of actions for victory were', str(pathScore) + str('.'))
        if(cheat):
            print('You cheated.')
            print('You teleported', teleport, 'times,')
            print('you changed the board', change, 'times and')
            print('you swaped your position with the goal', swap, 'times.')
        score = (s-1)*sd+sd-2
        if pathScore != None:
            score = pathScore
        score = int((score*hard - steg - rota - swap - change*((s*10)**d) - teleport*((s*10)**d))/score*25)
        print('Your score is', str(score) + '/200.')
        youHg = False
        pHg = hg
        if hg == None:
            hg = score
            youHg = True
        elif score > hg:
            hg = score
            youHg = True
        if youHg and pHg != None:
            print('You changed the highscore to', str(hg) + '/200. The former highscore was', str(pHg) + '/200.')
        elif pHg != None:
            print('The highscore is', str(hg) + '/200.')
        _pending_score = score
    if (yield from questionString_gen('Do you want to play again? Yes or no. ', ['yes', 'no'])) == 'yes':
        hg = yield from game_gen(hg)
    else:
        print('The final highscore is', str(hg)+'/200.')
    return hg


# --- Browser bridge: mirrors main.py's start_session()/send_command(cmd) ---
# --- contract, so game.js can drive this exactly like the other game.    ---

_session_gen = None
_output_buffer = None
_pending_score = None


def _capture_begin():
    global _output_buffer
    _output_buffer = io.StringIO()
    sys.stdout = _output_buffer


def _capture_end():
    global _output_buffer
    sys.stdout = sys.__stdout__
    text = _output_buffer.getvalue()
    _output_buffer = None
    return text


def _advance(send_value):
    global _session_gen, _pending_score
    _capture_begin()
    prompt = None
    ended = False
    try:
        if send_value is None:
            prompt = next(_session_gen)
        else:
            prompt = _session_gen.send(send_value)
    except StopIteration:
        ended = True
    output = _capture_end()
    score = _pending_score
    _pending_score = None
    return json.dumps({
        'output': output,
        'prompt': None if ended else prompt,
        'ended': ended,
        'score': score,
    })


def start_session():
    global _session_gen, _pending_score
    _pending_score = None
    _session_gen = game_gen(None)
    return _advance(None)


def send_command(cmd):
    return _advance(cmd)
