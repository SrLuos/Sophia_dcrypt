import secrets
from PIL import Image
mi_unicode = {
    '"': 404,
    "'": 405,
    " ": 0,
    "\n":1, 
    "a": 2,
    "b": 3,
    "c": 4,
    "d": 5,
    "e": 10,
    "f": 11,
    "g": 12,
    "h": 13,
    "i": 14,
    "j": 15,
    "k": 20,
    "l": 21,
    "m": 22,
    "n": 23,
    "ñ": 24,
    "o": 25,
    "p": 30,
    "q": 31,
    "r": 32,
    "s": 33,
    "t": 34,
    "u": 35,
    "v": 40,
    "w": 41,
    "x": 42,
    "y": 43,
    "z": 44,
    "A": 100,
    "B": 101,
    "C": 102,
    "D": 103,
    "E": 104,
    "F": 105,
    "G": 110,
    "H": 111,
    "I": 112,
    "J": 113,
    "K": 114,
    "L": 115,
    "M": 120,
    "N": 121,
    "Ñ": 122,
    "O": 123,
    "P": 124,
    "Q": 125,
    "R": 130,
    "S": 131,
    "T": 132,
    "U": 133,
    "V": 134,
    "W": 135,
    "X": 140,
    "Y": 141,
    "Z": 142,
    "0": 200,
    "1": 201,
    "2": 202,
    "3": 203,
    "4": 204,
    "5": 210,
    "6": 211,
    "7": 212,
    "8": 213,
    "9": 214,
    ",": 300,
    ".": 301,
    ";": 302,
    ":": 303,
    "?": 304,
    "{": 305,
    "}": 310,
    "[": 311,
    "]": 312,
    "/": 400,
    "-": 401,
    "+": 402,
    "*": 403,
    "_": 410,
    "#": 411
}

class NotFound(Exception):
    pass

class NonSense(NotFound):
    pass

INVERSO = {v: k for k, v in mi_unicode.items()}

#-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-. Utilidades -.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.

def luoscode(c):
    if c not in mi_unicode:
        raise NotFound(f"'{c}' no es un caracter encriptable")
    return mi_unicode[c]

def descomponer(lista):
    sex = []
    for i in lista:
        if type(i) == int:
            sex.extend(str(i).zfill(3))
        elif type(i) == list:
            sex.extend(str(j) for j in [0] * (3 - len(i)) + i)
        else:
            raise NonSense("Elemento no soportado")
    return [int(n) for n in sex]

def dividir_en_grupos(digitos, n=3):
    return [digitos[i:i + n] for i in range(0, len(digitos), n)]
#puta si lo lees
def agrupar(lista):
    return [int("".join(map(str, g))) for g in lista]

def sumar(pixeles, grupos, inicio=0):
    if inicio < 0:
        raise ValueError("inicio no puede ser negativo")
    if inicio + len(grupos) > len(pixeles):
        print(f"Aviso: faltan {inicio + len(grupos) - len(pixeles)} píxeles, el mensaje se truncará")
    out = []
    for i, pixel in enumerate(pixeles):
        j = i - inicio
        if 0 <= j < len(grupos):
            grupo = grupos[j]
            out.append([
                min(c - c % 10, 240) + grupo[k] if k < len(grupo) else c
                for k, c in enumerate(pixel)
            ])
        else:
            out.append(list(pixel))
    return out

def leer_unidades(pixeles, inicio, n_pixeles):
    return [c % 10 for px in pixeles[inicio:inicio + n_pixeles] for c in px]

def calcular_pos(longitud, ancho, total, ultimo_r):
    if total < 2 * longitud:
        raise NonSense("La imagen es demasiado pequeña para el mensaje y su semilla")
    base = min(ultimo_r // 10 * 10, 240)
    return longitud + ((longitud * base) // ancho) % (total - 2 * longitud + 1)

#-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-. Cifrado -.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-. 

def encriptar(texto, ruta_plantilla, ruta_salida="DatosCifrados.png"):
    mensaje = [luoscode(c) for c in texto]
    plantilla = Image.open(ruta_plantilla).convert("RGB")
    pixeles = [list(p) for p in plantilla.get_flattened_data()]
    ancho, _ = plantilla.size

    digitos = descomponer(mensaje)
    semilla = [1 + secrets.randbelow(2) for _ in digitos]

    cifrado = []
    for k, d in enumerate(digitos):
        if d in (4, 5):
            semilla[k] = 3
            cifrado.append(d)
        else:
            cifrado.append(d + semilla[k])

    pos = calcular_pos(len(mensaje), ancho, len(pixeles), pixeles[-1][0])

    resultado = sumar(pixeles, dividir_en_grupos(cifrado))
    resultado = sumar(resultado, dividir_en_grupos(semilla), pos) #Aún más puta si lo borras

    final = Image.new("RGB", plantilla.size)
    final.putdata([tuple(p) for p in resultado])
    final.save(ruta_salida)              # PNG: sin pérdida

#-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-. Descifrado -.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.

def desencriptar(ruta, longitud, ruta_output=None):
    imagen = Image.open(ruta).convert("RGB")
    pixeles = [list(p) for p in imagen.get_flattened_data()]
    ancho, _ = imagen.size

    pos = calcular_pos(longitud, ancho, len(pixeles), pixeles[-1][0])
    semilla = leer_unidades(pixeles, pos, longitud)
    cifrado = leer_unidades(pixeles, 0, longitud)

    digitos = [d if s == 3 else d - s for d, s in zip(cifrado, semilla)]
    codigos = agrupar(dividir_en_grupos(digitos))

    try:
        texto = "".join(INVERSO[c] for c in codigos)
    except KeyError as e:
        raise NotFound(f"Código {e} sin carácter: ¿longitud o imagen incorrectas?")

    if ruta_output is None: #Putona máxima :)
        return texto
    with open(ruta_output, "w", encoding="utf-8") as f:
        f.write(texto)

if __name__ == "__main__":
    texto = input("Introduzca su contraseña\n")
    ruta = input("Introduzca la ruta de la imagen plantilla\n")
    encriptar(texto, ruta)
    recuperado = desencriptar("DatosCifrados.png", len(texto))
    print(recuperado, "->", "OK" if recuperado == texto else "FALLO")
