# Self-assessment Hands-on 5 - Group03

## The deliverables
- [x] There is a JSON file with the operations performed over the data for linking them ("lodrefine/*-with-links.json")
- [x] There is a CSV file with the updated versions of the datasets ("csv/*-with-links.csv")
- [x] There is an RML file with the updated versions of the mappings ("mappings/airquality-with-links.rml")
- [x] There is an RDF file in the Turtle syntax with the data transformed into RDF ("rdf/airquality-with-links.ttl")
- [x] There is a SPARQL file with queries to verify the links ("rdf/queries-with-links.sparql")

## Every RDF file
- [x] Contains at least one owl:sameAs property

## Every owl:sameAs property
- [x] Links a resource in the dataset with another resource in an external dataset

## The SPARQL file
- [x] Includes at least 1 query
- [x] Contains queries that retrieve the data that would be needed in the application

## Every SPARQL query
- [x] Makes use of the ontology
- [x] Returns a non-empty result
- [x] Makes use of the owl:sameAs links

## Comments on the self-assessment (If required)

- The classes whose instances we can link are the municipality and the pollutants, as we said in Hands-on 1 and 2. The Turtle file has 11 owl:sameAs links. The municipality of Madrid is linked with Wikidata (Q2807), DBpedia and GeoNames (3117735). The pollutants CO (Q2025), O3 (Q36933), SO2 (Q5282), NO2 (Q207895), PM10 (Q48035511) and PM2.5 (Q48035814) are linked with Wikidata, and O3 and SO2 are also linked with DBpedia. We looked up the Wikidata identifiers and the GeoNames one in their pages before using them.
- The Turtle file has 26,273 triples. They are the 26,262 triples of Hands-on 4 plus the 11 links, and nothing else changed. We checked it with a script (rdflib). The new mapping is the old one with the new source files and the owl:sameAs rules.
- We ran the queries of "queries-with-links.sparql" with rdflib and all of them return results. They answer questions of "applicationRequirements.html": the stations that measure a pollutant, the hourly values of a pollutant at one station and the links of the municipality.
- The Turtle file was made by running Morph-KGC with "mappings/configuration-with-links.ini" and converting the result to Turtle with rdflib. The same was done in Hands-on 4. Here we only give the Turtle file, as the slides say.
- The GitHub branch of this hands-on starts from the branch of Hands-on 4, because the mappings need the CSV files that were added there (the helper files "pollutants.csv", "station-types.csv" and "estaciones-contaminantes.csv").
- The group leader prepared the deliverables and the other members take part by reviewing them in the pull request.

## Differences with Hands-on 1, 2, 3 and 4

- We did not use the reconciliation service of OpenRefine, we did not have time. We looked up the entities ourselves and added the links to the CSV files. The JSON files in "lodrefine" have the operations that add the link columns in the OpenRefine format, but we wrote them by hand and did not export them from an OpenRefine project.
- BTX has no link. It is a group of pollutants (benzene, toluene and xylene) and a search for BTX in Wikidata gives no item for the group, so it would need more than one link. For PM10 Wikidata has two items, "PM10 (including PM 2.5)" (Q48035511) and "PM 10 (excluding PM 2.5)". We used the first one, because our PM10 has all the particles up to 10 micrometers.
- Stations have no links of their own (in Hands-on 1 we proposed to link them by coordinates or name with other datasets). Their link is only through the municipality. We did not link the streets or the station types either.
- The hourly data has a new column MAGNITUD_WIKIDATA with the Wikidata item of the magnitudes 1, 6, 9, 10 and 14. The mapping reads this file but does not use the column, because the link is written in the pollutant individuals. The magnitudes 7, 8, 12, 20, 30 and 35 are not in the sample, as in Hands-on 4.
- In Hands-on 1 we proposed to link the municipality with Wikidata, DBpedia and GeoNames. All three are done. For the pollutants we did Wikidata, and DBpedia only for O3 and SO2, because we did not check the DBpedia page of the others.
- In Hands-on 2 we said that NO2 and BTX would be linked. NO2 is done now. BTX is not, for the reason above.
- The links are in three new CSV files: "212629-0-estaciones-control-aire-with-links.csv" (the stations file of Hands-on 3 plus the columns MUNICIPIO_WIKIDATA, MUNICIPIO_DBPEDIA and MUNICIPIO_GEONAMES), "pollutants-with-links.csv" (the helper file of Hands-on 4 plus the columns WIKIDATA and DBPEDIA) and the sample of the hourly data with the new column. The "-updated" files and the helper files of the other hands-on are not changed.
- The ontology and "analysis.html" are not changed. The links use owl:sameAs, which is not defined in our ontology.
- The sample of the hourly data is still the same three days and five magnitudes of Hands-on 4, with the same limits.

## Note (December 2026)

Some files of this hands-on were changed after the feedback of the professor. The changes and the new figures are in "correctionsHO_evaluation_1.md".
