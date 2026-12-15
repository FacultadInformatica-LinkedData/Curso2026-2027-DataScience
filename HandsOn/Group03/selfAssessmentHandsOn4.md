# Self-assessment Hands-on 4 - Group03

## The mappings
- [x] There is an RML file with the mappings ("mappings/airquality.rml")
- [ ] There is a YML file with the mapping rules (optional, we did not do it)

## The RDF files
- [x] Use the .ttl extension
- [x] Are serialized in the Turtle format
- [x] Follow the resource naming strategy
- [x] Use class and property URIs that are the same as those used in the ontology
- [x] There is a SPARQL file with queries to verify the data ("rdf/queries.sparql")

## The URIs in the RDF files
- [x] Are readable and have some meaning
- [x] Are not encoded as strings
- [x] Do not contain a double slash

## The individuals in the RDF files
- [x] Have a label with the name of the individual
- [x] Have a type

## The values in the RDF files
- [x] Are trimmed
- [x] Are properly encoded
- [x] Include their datatype
- [x] Use the correct datatype

## Comments on the self-assessment (If required)

- We used Morph-KGC with the RML mappings. From the Group03 directory the command is "python3 -m morph_kgc mappings/configuration.ini". The mappings read the "-updated" CSV files of Hands-on 3.
- The Turtle file has 26,262 triples: 24 stations, 3 station types, 1 municipality, 7 pollutants and 3,240 measurements. Moodle asks for an N-Triples file and the slides ask for Turtle, so we added "rdf/airquality.nt" too. It has the same triples.
- We checked the Turtle file with a script (rdflib). All classes and properties are in our ontology, all individuals have a type and a label, and the queries of "queries.sparql" return what we expected. For example, the hourly CO values of Plaza de España on 30 September 2026 are the same as in the sample of Hands-on 2.
- Each row of the hourly file has the 24 hours in columns, so the mapping has one triples map for each hour (H01 to H24), as we said in Hands-on 3.
- The validity flags (V, N, M) are kept as they are. We still do not know what they mean or the units of the values.
- There are no links to other datasets yet.
- The group leader prepared the deliverables and the other members take part by reviewing them in the pull request.

## Differences with Hands-on 1, 2 and 3

We wrote here everything that is not the same as in the previous hands-on, so the four of them can be read together. This pull request only adds files. We did not change the ontology, "analysis.html" or any file of the other hands-on.

- Data files. Hands-on 1 and 2 talk about the original CSV files (for example the 80,258 rows of the hourly file). The mappings use the "-updated" files of Hands-on 3, which have the same number of rows but fewer columns. For this reason the municipality is a fixed value (28079) and not built from the columns PROVINCIA and MUNICIPIO as in "analysis.html", because those columns were removed in Hands-on 3. We checked that the code of all the stations starts with 28079.
- Only a part of the hourly data. The complete file would give about 1.9 million measurements and an RDF file of more than 1 GB, too big for GitHub. We took only three days (28, 29 and 30 September 2026) and the magnitudes 1, 6, 9, 10 and 14, without changing any value (file "csv/201200-1-calidad-aire-horario-updated-sample.csv"). The sample has 22 of the 24 stations: station 55 never has hourly data (as we said in Hands-on 1 and 2) and station 11 has no rows of those magnitudes. This means that the RDF cannot answer the hourly questions of "applicationRequirements.html" for other days.
- Pollutants. In Hands-on 2 we wrote that the magnitudes 6 and 14 are confirmed by the data, that 1, 9 and 10 are only consistent with SO2, PM2.5 and PM10, and that 7, 8, 12, 20, 30 and 35 would not get a pollutant until their meaning is confirmed. We kept that: we only transform the magnitudes 1, 6, 9, 10 and 14 (1, 9 and 10 are still not fully confirmed), so there are no measurements of NO2 or BTX. The pollutants NO2 and BTX exist only because the stations file says that some stations measure them, and they do not have a magnitude code (as we said for BTX in Hands-on 2).
- Stations and measurements that do not match. The differences that we found in Hands-on 2 are now in the RDF, because we did not change the data. In the sample, stations 4 and 54 have measurements of PM10 and PM2.5 and station 60 of PM2.5, but the stations file does not mark those pollutants for them, so these stations have no "measuresPollutant" for them. Station 4 is marked as SO2 in the stations file but it has no SO2 measurements.
- Station type labels. The updated stations file has the type names in Spanish (for example "Urbana tráfico"). We used the English names of the sample of Hands-on 2 ("Urban traffic", "Urban background" and "Suburban"), from the new file "csv/station-types.csv". The names of the stations stay as in the data, like in Hands-on 2.
- Labels of the measurements. The sample of Hands-on 2 did not give a label to the measurements. We added one (for example "Measurement 28079004 6 2026-09-30 H01") because the slides ask for a label in every individual. Their URIs follow the same pattern as in "analysis.html".
- Columns that we do not use, as in Hands-on 2: the street fields (COD_VIA, VIA_CLASE, VIA_PAR, VIA_NOMBRE), CODIGO_CORTO and the type name NOM_TIPO.
- More files in the csv directory. Besides the "-updated" files of Hands-on 3 there are now the sample file and three small files that we made for the mappings: "pollutants.csv" (code and name of the pollutants we could match), "station-types.csv" and "estaciones-contaminantes.csv" (one row for each pollutant marked as true in the stations file, because the mapping cannot filter rows).

## Note (December 2026)

Some files of this hands-on were changed after the feedback of the professor. The changes and the new figures are in "correctionsHO_evaluation_1.md".
