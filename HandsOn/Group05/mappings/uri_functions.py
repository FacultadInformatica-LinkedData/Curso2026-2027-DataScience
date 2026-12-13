import re
import unicodedata
from decimal import Decimal

BASE = "https://example.org/paseoverde/"
FUNCION = BASE + "function/"


def limpiar_nombre(nombre):
    # Quitar las tildes y separar las palabras con guiones.
    nombre = nombre.casefold()
    nombre = unicodedata.normalize("NFKD", nombre)
    nombre = nombre.encode("ascii", "ignore").decode("ascii")
    nombre = re.sub(r"[^a-z0-9]+", "-", nombre)
    return nombre.strip("-")


@udf(
    FUNCION + "resourceUri",
    tipo=FUNCION + "kind",
    nombre=FUNCION + "label",
    codigo=FUNCION + "identifier",
)
def crear_uri(tipo, nombre, codigo):
    # El mismo distrito puede venir como 21 o como 21.0.
    if tipo == "Distrito":
        codigo = str(int(Decimal(str(codigo))))

    nombre_limpio = limpiar_nombre(nombre)
    return f"{BASE}resource/{tipo}/{nombre_limpio}-{codigo}"
