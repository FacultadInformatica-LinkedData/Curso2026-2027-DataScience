import pandas as pd
import streamlit as st
from pyproj import Transformer
from rdflib import Graph
from pathlib import Path

RUTA = Path(__file__).resolve().parent / "vehiculos-electricos-with-links.ttl"
st.set_page_config(page_title="EcoCharge Madrid", layout="wide")
st.title("EcoCharge Madrid")
st.write("Puntos de recarga de vehículos eléctricos en Madrid (Grupo 06)")

# Cargar grafo RDF y sacar los datos con SPARQL
g = Graph()
g.parse(RUTA, format="turtle")

consulta = """
PREFIX ns1: <http://madrid-recarga.linkeddata.es/group06/ontology#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?nombre ?distrito ?barrio ?operador ?equipos ?caracteristicas ?emplazamiento ?x ?y ?wdDistrito ?wdBarrio ?wdOperador
WHERE {
  ?punto a ns1:PuntoRecarga ;
         rdfs:label ?nombre ;
         ns1:numeroEquipo ?equipos ;
         ns1:caracteristicas ?caracteristicas ;
         ns1:tieneUbicacion ?ubi .
  ?ubi ns1:emplazamiento ?emplazamiento ;
       ns1:puntoX ?x ;
       ns1:puntoY ?y ;
       ns1:ubicadoEnBarrio ?barrioUri .
  ?barrioUri ns1:nombreBarrio ?barrio ;
             owl:sameAs ?wdBarrio ;
             ns1:ubicadoEnDistrito ?distritoUri .
  ?distritoUri ns1:nombreDistrito ?distrito ;
               owl:sameAs ?wdDistrito .
  OPTIONAL {
    ?punto ns1:gestionadoPor ?opUri .
    ?opUri ns1:nombreOperador ?operador .
    OPTIONAL { ?opUri owl:sameAs ?wdOperador . }
  }
}
"""

# Pasar coordenadas UTM (ETRS89 Madrid) a latitud y longitud para el mapa
transformer = Transformer.from_crs("EPSG:25830", "EPSG:4326")

datos = []
for row in g.query(consulta):
    lat, lon = transformer.transform(float(row.x), float(row.y))
    datos.append({
        "Estacion": str(row.nombre), "Distrito": str(row.distrito), "Barrio": str(row.barrio),
        "Operador": str(row.operador) if row.operador else "Sin especificar", "Equipos": int(row.equipos),
        "Emplazamiento": str(row.emplazamiento), "Caracteristicas": str(row.caracteristicas),
        "Wikidata_Distrito": str(row.wdDistrito), "Wikidata_Barrio": str(row.wdBarrio),
        "Wikidata_Operador": str(row.wdOperador) if row.wdOperador else "", "lat": lat, "lon": lon
    })

df = pd.DataFrame(datos)
df = df.sort_values(by="Equipos", ascending=False)

# Filtros laterales
st.sidebar.header("Filtros")
busqueda = st.sidebar.text_input("Buscar calle o barrio")

lista_distritos = ["Todos"] + sorted(df["Distrito"].unique())
distrito = st.sidebar.selectbox("Distrito", lista_distritos)

lista_operadores = ["Todos"] + sorted(df["Operador"].unique())
operador = st.sidebar.selectbox("Operador", lista_operadores)

conector = st.sidebar.selectbox("Conector", ["Todos", "CCS", "CHAdeMO", "Mennekes / Tipo 2"])

# Aplicar filtros
filtrado = df.copy()

if busqueda != "":
    texto = busqueda.lower()
    filtrado = filtrado[
        filtrado["Estacion"].str.lower().str.contains(texto, regex=False) # Evitar que se introduzcan regex
        | filtrado["Barrio"].str.lower().str.contains(texto, regex=False)
    ]

if distrito != "Todos":
    filtrado = filtrado[filtrado["Distrito"] == distrito]

if operador != "Todos":
    filtrado = filtrado[filtrado["Operador"] == operador]

if conector != "Todos":
    car = filtrado["Caracteristicas"].str.lower()
    if conector == "CCS":
        filtrado = filtrado[car.str.contains("ccs")]
    elif conector == "CHAdeMO":
        filtrado = filtrado[car.str.contains("chademo")]
    elif conector == "Mennekes / Tipo 2":
        filtrado = filtrado[
            car.str.contains("mennekes") | car.str.contains("tipo 2") | car.str.contains("22kw")
            | car.str.contains("22 kw")
        ]

# Resumen
c1, c2, c3 = st.columns(3)
c1.metric("Estaciones", len(filtrado))
c2.metric("Equipos", int(filtrado["Equipos"].sum()))
c3.metric("Distritos", filtrado["Distrito"].nunique())

# Mapa y tabla
if len(filtrado) == 0:
    st.warning("No se han encontrado estaciones con esos filtros.")
else:
    st.map(filtrado[["lat", "lon"]])
    st.dataframe(filtrado.drop(columns=["lat", "lon"]))