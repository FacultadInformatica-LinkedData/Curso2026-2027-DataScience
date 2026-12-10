**Nombre del Proyecto:** Aplicación de Gastronomía en Madrid

**Grupo:** Group08

**Miembros del grupo:** Yaoyao Ji, Jiamin Wang, Erika He, Siyue Chen, Xinru Wu

# Hands-On Assignment 4

## 1. ¿Qué hemos hecho en esta cuarta práctica?

En esta cuarta práctica hemos trabajado con RML para transformar nuestros datasets de barrios y mercados de Madrid en datos RDF, utilizando los archivos CSV actualizados en la práctica anterior.

Hemos definido las reglas de transformación siguiendo la ontología desarrollada en la segunda práctica, estableciendo las clases, propiedades, tipos de datos y URI correspondientes a cada recurso.

Para realizar los mappings, hemos utilizado dos métodos diferentes. En el caso del dataset de barrio, hemos escrito las reglas utilizando YARRRML y posteriormente hemos empleado la herramienta Matey para convertirlas a RML. En el caso del dataset de mercados-updated, hemos escrito directamente las reglas RML con sintaxis Turtle utilizando Visual Studio Code.

Además, hemos relacionado los mercados con sus respectivos barrios y los barrios con sus distritos. Para realizar la transformación hemos utilizado Morph-KGC, obteniendo los datos RDF a partir de nuestros datasets.

## 2. Dificultades que hemos encontrado

Una de las principales dificultades ha sido comprender la estructura de los archivos RML y YARRRML, así como establecer la correspondencia entre las columnas de los CSV y las propiedades de nuestra ontología.

También hemos tenido que familiarizarnos con la herramienta Matey y comprender las diferencias entre escribir las reglas directamente en RML y hacerlo mediante YARRRML.

Otra dificultad ha sido establecer las relaciones entre ambos datasets mediante las condiciones de unión (JOIN), ya que algunos códigos de distrito tenían formatos diferentes. Para solucionarlo, hemos tenido que normalizar estos valores.

Por último, hemos tenido que configurar Morph-KGC y comprobar que los datos generados respetan los tipos de datos y la estrategia de nombrado de recursos definidos anteriormente.

## 3. Archivos entregados

- barrio_mapping.rml
- mercados.rml
- barrio_yarrml.yaml
- mercados-barrios.nt
- selfAssessmentHandsOn4.md

Los archivos RML y YML contienen las reglas de transformación, mientras que los archivos N-Triples contienen los datos RDF generados a partir de nuestros datasets.

## 4. Conclusión

Esta práctica nos ha permitido comprender cómo transformar datos estructurados en RDF mediante RML y aplicar la ontología desarrollada anteriormente a nuestros datos reales.

Además, gracias al uso de dos métodos diferentes, hemos podido conocer las diferencias entre RML y YARRRML y comprender cómo herramientas como Matey facilitan la creación de mappings.

Finalmente, hemos aprendido a utilizar Morph-KGC y a relacionar diferentes fuentes de datos para generar un grafo de conocimiento.
