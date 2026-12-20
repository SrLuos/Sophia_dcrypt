import secrets
from PIL import Image

mi_unicode = {
    '"': 404, "'": 405, " ": 0, "\n": 1,
    "a": 2, "b": 3, "c": 4, "d": 5, "e": 10, "f": 11, "g": 12, "h": 13,
    "i": 14, "j": 15, "k": 20, "l": 21, "m": 22, "n": 23, "ñ": 24, "o": 25,
    "p": 30, "q": 31, "r": 32, "s": 33, "t": 34, "u": 35, "v": 40, "w": 41,
    "x": 42, "y": 43, "z": 44,
    "A": 100, "B": 101, "C": 102, "D": 103, "E": 104, "F": 105, "G": 110,
    "H": 111, "I": 112, "J": 113, "K": 114, "L": 115, "M": 120, "N": 121,
    "Ñ": 122, "O": 123, "P": 124, "Q": 125, "R": 130, "S": 131, "T": 132,
    "U": 133, "V": 134, "W": 135, "X": 140, "Y": 141, "Z": 142,
    "0": 200, "1": 201, "2": 202, "3": 203, "4": 204, "5": 210, "6": 211,
    "7": 212, "8": 213, "9": 214,
    ",": 300, ".": 301, ";": 302, ":": 303, "?": 304, "{": 305, "}": 310,
    "[": 311, "]": 312, "/": 400, "-": 401, "+": 402, "*": 403, "_": 410,
    "#": 411,
}
INVERSO = {v: k for k, v in mi_unicode.items()}

#-.-.-.-.-.-.-.-.-.-.-.-.-.-.-. Excepciones -.-.-.-.-.-.-.-.-.-.-.-.-.-.-.

class NotFound(Exception):
    def __init__(self, *args):
        super().__init__(*args)
        print("There is something needed but not found")

class NonSense(NotFound):
    def __init__(self, *args):
        super().__init__(*args)
        print("what you wanna do makes no sense or there is no method to do it")

class SeedError(NotFound):
    def __init__(self, *args):
        super().__init__(*args)
        print("There is something wrong with the seed")

#-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-. Matrix -.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.

class Matrix(list):

    def status(self):
        if not self:
            return "empty"
        if isinstance(self[0], (str, list, tuple, dict, set)):
            return "matrix"
        return "flat list"

    def get_flat(self):
        return Matrix(j for i in self for j in i)

    def rebuild(self, n=3):
        """Lista plana -> lista de grupos de n elementos."""
        return Matrix(Matrix(self[i:i + n]) for i in range(0, len(self), n))

    def descomponer(self):
        """Códigos (ints) o grupos de dígitos -> lista plana de dígitos, 3 por elemento."""
        sex = []
        for i in self:
            if isinstance(i, int):
                sex.extend(str(i).zfill(3))
            elif isinstance(i, list):
                sex.extend(str(j) for j in [0] * (3 - len(i)) + list(i))
            else:
                raise NonSense("Elemento no soportado")
        return Matrix(int(n) for n in sex)

    def agrupar(self):
        """[[0,1,3],[0,3,5]] -> [13, 35]"""
        return Matrix(int("".join(map(str, g))) for g in self)

    def leer_unidades(self, inicio, n_pixeles):
        """Unidades de cada canal de los píxeles inicio..inicio+n_pixeles-1."""
        return Matrix(c % 10 for px in self[inicio:inicio + n_pixeles] for c in px)

    def sumar(self, grupos, inicio=0):
        """Suma los grupos de dígitos a los píxeles a partir de la posición inicio."""
        if inicio < 0:
            raise ValueError("inicio no puede ser negativo")
        if inicio + len(grupos) > len(self):
            print(f"Aviso: faltan {inicio + len(grupos) - len(self)} píxeles, el mensaje se truncará")
        out = Matrix()
        for i, pixel in enumerate(self):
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

#-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-. Utilidades -.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.

def luoscode(c):
    if c not in mi_unicode:
        raise NotFound(f"'{c}' no es un caracter encriptable")
    return mi_unicode[c]

def calcular_pos(longitud, ancho, total, ultimo_r):
    if total < 2 * longitud:
        raise NonSense("La imagen es demasiado pequeña para el mensaje y su semilla")
    base = min(ultimo_r // 10 * 10, 240)
    return 4+longitud + ((longitud * base) // ancho) % (total - 2 * longitud + 1)

#-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-. Cifrado -.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-

def encriptar(texto, ruta_plantilla, ruta_salida="DatosCifrados.png"):
    mensaje = Matrix(luoscode(c) for c in texto)
    plantilla = Image.open(ruta_plantilla).convert("RGB")
    pixeles = Matrix(list(p) for p in plantilla.get_flattened_data())
    ancho, _ = plantilla.size

    digitos = mensaje.descomponer()
    semilla = Matrix(1 + secrets.randbelow(2) for _ in digitos)


    cifrado = Matrix()
    for k, d in enumerate(digitos):
        if d in (4, 5):
            semilla[k] = 3
            cifrado.append(d)
        else:
            cifrado.append(d + semilla[k])
    else:
        cifrado.extend([0,0,0])
        semilla.extend([0,0,0])

    pos = calcular_pos(len(mensaje), ancho, len(pixeles), pixeles[-1][0])

    resultado = pixeles.sumar(cifrado.rebuild())
    resultado = resultado.sumar(semilla.rebuild(), pos)
    resultado= resultado.get_flat()

    #Aletorizador
    
    import random
    index=0
    for i in resultado:
        if index in range(0,len(cifrado)):
            index+=1
            continue
        elif index in range(3*pos, 3*pos+len(semilla)+3):
            index+=1
            continue
        else:
            num=random.randint(0,5)
            resultado[index]=i+num
            index+=1

    resultado=resultado.rebuild()


    final = Image.new("RGB", plantilla.size)
    final.putdata([tuple(p) for p in resultado])
    final.save(ruta_salida)              # PNG: sin pérdida

#-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.- Descifrado -.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-

def desencriptar(ruta, ruta_output=None):
    imagen = Image.open(ruta).convert("RGB")
    pixeles = Matrix(list(p) for p in imagen.get_flattened_data())
    ancho, _ = imagen.size

    msg=[]
    for i in pixeles.get_flat():
        if i%10==0:
            break
        else:
            msg.append((i%10))
    length=len(msg)//3

    pos = calcular_pos(length, ancho, len(pixeles), pixeles[-1][0])
    semilla = pixeles.leer_unidades(pos, length)
    cifrado = pixeles.leer_unidades(0, length)

    if any(s not in (1, 2, 3) for s in semilla):
        raise SeedError("La semilla no se encuentra donde se espera o falta")

    digitos = Matrix(d if s == 3 else d - s for d, s in zip(cifrado, semilla))
    if any(not 0 <= d <= 5 for d in digitos):
        raise SeedError("Dígito fuera de rango: imagen o longitud incorrectas")

    codigos = digitos.rebuild().agrupar()
    try:
        texto = "".join(INVERSO[c] for c in codigos)
    except KeyError as e:
        raise NotFound(f"Código {e} sin carácter: ¿longitud o imagen incorrectas?")

    print(f"últimos pixeles: {pixeles[-10:-1]}")

    if ruta_output is None:
        return texto
    with open(ruta_output, "w", encoding="utf-8") as f:
        f.write(texto)


if __name__ == "__main__":
    texto = input("Introduzca su contraseña\n")
    ruta = input("Introduzca la ruta de la imagen plantilla\n")
    encriptar(texto, ruta)
    recuperado = desencriptar("DatosCifrados.png")
    print(recuperado, "->", "OK" if recuperado == texto else "FALLO")