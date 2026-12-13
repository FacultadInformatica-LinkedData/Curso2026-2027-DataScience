**Nombre del Proyecto:** Aplicación de Gastronomía en Madrid

**Grupo:** Group08

**Miembros del grupo:** Yaoyao Ji, Jiamin Wang, Erika He, Siyue Chen, Xinru Wu

# Hands-On Assignment 5

## 1. ¿Qué hemos hecho en esta cuarta práctica?

En esta quinta práctica hemos trabajado con el enlazado de datos RDF con fuentes de datos externas. Para ello, hemos identificado las clases de nuestra ontología cuyas instancias podían enlazarse con Wikidata, siendo estas Mercado, Barrio y Distrito.

Hemos utilizado OpenRefine para realizar la reconciliación de las entidades y hemos añadido nuevas columnas a nuestros archivos CSV para almacenar las URI obtenidas. Posteriormente, hemos actualizado los archivos RML de la práctica anterior, incorporando la propiedad owl:sameAs para relacionar nuestros recursos con las entidades de Wikidata.

Finalmente, hemos utilizado Morph-KGC para generar los datos RDF en formato N-Triples y RDFLib para convertirlos a Turtle. Además, hemos escrito varias consultas SPARQL para comprobar los enlaces generados, contabilizar las entidades reconciliadas e identificar aquellas que no disponen de un enlace externo.

## 2. Dificultades que hemos encontrado

Una de las principales dificultades ha sido realizar la reconciliación mediante OpenRefine, ya que algunas de las coincidencias propuestas no correspondían exactamente con nuestras entidades. En aquellos casos en los que no hemos encontrado una correspondencia adecuada, hemos decidido dejar los valores vacíos para evitar enlaces incorrectos.

Otra dificultad ha sido actualizar los archivos RML, comprendiendo el funcionamiento de la propiedad owl:sameAs y asegurándonos de que los enlaces externos se generaban como URI y no como cadenas de texto.

Por último, hemos tenido que comprender las diferencias entre los formatos N-Triples y Turtle, realizar la conversión entre ambos formatos y comprobar que las propiedades utilizadas en las consultas SPARQL coincidían con las de los datos RDF generados.

## 3. Archivos entregados

- Barrios-with-links.json
- mercados-with-links.json
- Barrios-with-links.csv
- mercados-with-links.csv
- Barrios-with-links.rml
- mercados-with-links.rml
- madrid-gastronomia-with-links.nt
- madrid-gastronomia-with-links.ttl
- queries-with-links.sparql
- selfAssessmentHandsOn5.md

Los archivos JSON contienen las operaciones realizadas en OpenRefine, mientras que los archivos CSV contienen los datos actualizados con los enlaces a Wikidata.

Los archivos RML contienen las reglas de transformación actualizadas y los archivos NT y TTL contienen los datos RDF generados con los enlaces externos. Por último, el archivo SPARQL contiene las consultas utilizadas para comprobar los resultados obtenidos.
## 4. Conclusión

Esta práctica nos ha permitido comprender la importancia del enlazado de datos RDF con fuentes externas y cómo este proceso permite enriquecer nuestro grafo de conocimiento.

Además, hemos aprendido a utilizar OpenRefine para reconciliar entidades con Wikidata y a incorporar enlaces externos mediante la propiedad owl:sameAs.

Hemos conseguido enlazar 44 de los 45 mercados, 127 de los 131 barrios y los 21 distritos, obteniendo un porcentaje de reconciliación global del 97,46 %.

Finalmente, hemos aprendido a utilizar consultas SPARQL para comprobar los datos generados y verificar los resultados del proceso de reconciliación, completando así una nueva etapa en la generación de Linked Data.
