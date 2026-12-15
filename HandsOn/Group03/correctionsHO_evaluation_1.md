# Corrections after HO_evaluation_1 - Group03

This file explains what we changed after the feedback in "HO_evaluation_1.md". We also used this round to fix the weak points that we had written in our self-assessments, so everything that changed is listed here. The self-assessments of Hands-on 1 to 5 are not changed: the figures that they give (for example 26,262 and 26,273 triples) are the figures of the version that we delivered at that moment. The current figures are the ones in this file.

## 1. Ontology: the type of the station should be represented in a hierarchy

- We removed the class aq:StationType, the object property aq:hasStationType and the datatype property aq:hasTypeCode.
- We added three subclasses of aq:Station: aq:UrbanTrafficStation (type code UT), aq:UrbanBackgroundStation (UF) and aq:SuburbanStation (S). Each one has rdfs:subClassOf aq:Station, a label and a comment in English.
- The ontology now has 7 classes, 4 object properties and 13 datatype properties (we added aq:hasUnit, see section 4). Every property still has one domain and one range.
- File: "ontology/airquality.ttl" (versionInfo 0.2).

## 2. RDF graph: categorical types should instantiate classes

- Each station is now an instance of aq:Station and of its subclass (rdf:type). There are no individuals of station types anymore and no aq:hasStationType triples.
- The mapping does it with a join. The helper file "csv/station-types.csv" has a new column CLASS (UT is UrbanTrafficStation, UF is UrbanBackgroundStation, S is SuburbanStation). The triples map "StationClass" builds the class URI from CLASS, and the triples map "Station" uses it as object of rdf:type with the join condition COD_TIPO = COD_TIPO. We kept rr:class aq:Station.
- Result: 12 UrbanBackgroundStation, 9 UrbanTrafficStation and 3 SuburbanStation, the same numbers as in "analysis.html".
- Query 1 of "rdf/queries.sparql" used aq:hasStationType. Now it gets the type with rdf:type.

## 3. RDF graph: URIs of individuals should be readable and meaningful

Our URIs were not auto-increased integers, but the stations and the municipality used number codes (Station/28079004, Municipality/28079), which are not easy to read. Now all the individuals use names:

- Station: Station/{STATION_ID}, for example Station/PlazaDeEspana. STATION_ID is the station name without accents, spaces or dots. It is made in OpenRefine (see section 5) and it is unique for the 24 stations.
- Municipality: Municipality/Madrid.
- Measurement: Measurement/{STATION_ID}-{pollutant}-{date}-H{hour}, for example Measurement/PlazaDeEspana-CO-2026-09-30-H01.
- Pollutant: Pollutant/{short name}, as before (Pollutant/CO, Pollutant/NO2...), using the short names of the official documentation.
- The official codes are still in the data as values: aq:hasStationCode "28079004", aq:hasMagnitudeCode 6, aq:hasMunicipalityCode "28079".
- The labels of the measurements follow the same idea (for example "Measurement PlazaDeEspana CO 2026-09-30 H01").

## 4. Official documentation of the hourly dataset

In Hands-on 1 to 5 we said that the meaning of some magnitude codes, the units and the flags were not confirmed. We found the official documentation of the dataset on the portal ("Intérprete de ficheros de datos horarios, diarios y tiempo real", file 201200-17-calidad-aire-horario.pdf). Its annex II gives:

- 1 SO2, 6 CO, 7 NO, 8 NO2, 9 PM2.5, 10 PM10, 12 NOx, 14 O3, 20 toluene (TOL), 30 benzene (BEN), 35 ethylbenzene (EBE).
- Units: mg/m3 for CO and µg/m3 for all the other codes of our file.
- The hours are in local time of Madrid, and H24 is the last hour of the day.
- The letters V, N and M are called validation code, but the document does not define each letter. We still keep the flag as it is.

What we changed with this:

- Every code has its own pollutant individual now. There are 12 pollutants: the 11 codes and BTX. BTX is only used for the BTX column of the stations file, because it is a group (the xylenes have other codes that are not in our file).
- New datatype property aq:hasUnit (domain aq:Pollutant, range xsd:string).
- The labels of the pollutants have the full name in English, for example "Carbon monoxide (CO)".
- The sample of the hourly data has the same three days (28, 29 and 30 September 2026) but now all the 11 magnitudes, not only 1, 6, 9, 10 and 14. So now there are measurements of NO2 (and of NO, NOx, toluene, benzene and ethylbenzene). The 135 rows of the old sample are still in the new one with the same values.
- "analysis.html" now says that the codes and the units are confirmed by this document.

## 5. OpenRefine

- We ran the JSON files of Hands-on 3 again in OpenRefine 3.8.7 over the original CSV files, and the result is exactly the same as the "-updated" files of Hands-on 3 (all the cells are equal).
- We added two operations to the hourly file and one to the stations file, so the URIs can be built from the data: STATION_ID (stations file, from ESTACION), and STATION_ID (with cross() over the stations project) and POLLUTANT (from MAGNITUD) in the hourly file. The JSON files in "openrefine" are the full history exported from OpenRefine, and the "-updated" CSV files were exported again.
- The sample is now made in OpenRefine too (remove the rows that are not of the three days). Its operation is in the new file "openrefine/horario-sample-operations.json".
- Linking (Hands-on 5). In Hands-on 5 the JSON files of "lodrefine" were written by hand. Now we used the reconciliation service of Wikidata in OpenRefine (https://wikidata.reconci.link/en/api). For each pollutant we chose the right candidate (operations recon and recon-judge-similar-cells). The municipality was reconciled with the type "municipality of Spain" (Q2074737) and Madrid (Q2807) was matched automatically. The DBpedia and GeoNames links are made in OpenRefine from the Wikidata item (we fetch the item and take the English Wikipedia title for DBpedia and the property P1566 for GeoNames). The three JSON files in "lodrefine" are the histories exported from OpenRefine.
- PM2.5 and PM10 were not found by the service with our names, so we matched them with the items that we had in Hands-on 5 (Q48035814 and Q48035511). BTX has no good candidate and is not matched.

## 6. Links (Hands-on 5)

- There are 23 owl:sameAs links now (11 in Hands-on 5).
- Madrid: Wikidata Q2807, DBpedia Madrid and GeoNames 6359304. In Hands-on 5 we used GeoNames 3117735, which is the populated place. The Wikidata item of Madrid gives 6359304, which is the municipality, and our class is aq:Municipality, so we changed it.
- 11 pollutants with Wikidata: SO2 Q5282, CO Q2025, NO Q207843, NO2 Q207895, PM2.5 Q48035814, PM10 Q48035511, NOx Q20962970, O3 Q36933, toluene Q15779, benzene Q2270, ethylbenzene Q409184.
- 9 of them also with DBpedia (all except PM2.5 and PM10, which have no English Wikipedia page). We checked in the DBpedia SPARQL endpoint that each DBpedia resource exists and has owl:sameAs to the same Wikidata item.
- BTX has no link, as in Hands-on 5. Toluene and benzene, which are part of BTX, are linked as separate pollutants.
- Stations still have no owl:sameAs. A station is not the same thing as the place where it is (for example the park), so owl:sameAs would be wrong. It would need another property.

## 7. Files

Changed:
- "analysis.html": schema of COD_TIPO and ESTACION, units, codes confirmed, URI patterns (no StationType path, new Station, Municipality and Measurement patterns), counts of section 4 and a note about this update.
- "ontology/airquality.ttl" and "ontology/airquality-example.ttl" (the example now uses station:PlazaDeEspana a aq:Station, aq:UrbanTrafficStation and municipality:Madrid; its 52 triples are all in the generated RDF).
- "openrefine/estaciones-operations.json" and "openrefine/horario-operations.json" (same operations as before plus the new columns).
- "csv/212629-0-estaciones-control-aire-updated.csv" (new column STATION_ID) and "csv/201200-1-calidad-aire-horario-updated.csv" (new columns STATION_ID and POLLUTANT). All the other columns and rows are the same.
- "csv/201200-1-calidad-aire-horario-updated-sample.csv" (11 magnitudes), "csv/pollutants.csv" (12 pollutants, new column UNIT), "csv/station-types.csv" (new column CLASS), "csv/estaciones-contaminantes.csv" (new column STATION_ID).
- "mappings/airquality.rml" and "mappings/airquality-with-links.rml".
- "rdf/airquality.ttl", "rdf/airquality.nt", "rdf/queries.sparql" (query 1 changed, query 4 uses the magnitude code, queries 4 and 5 show the unit, new query 6).
- The three "-with-links" CSV files, the three JSON files of "lodrefine", "rdf/airquality-with-links.ttl" and "rdf/queries-with-links.sparql" (queries 5 and 7 show the unit, new queries 8 and 9).
- "selfAssessmentHandsOn2.md" to "selfAssessmentHandsOn5.md": only one line at the end that points to this file.

Added:
- "openrefine/horario-sample-operations.json" and this file.

Removed: nothing.

## 8. New figures (checked with rdflib)

- "rdf/airquality.ttl" (Hands-on 4): 72,936 triples. 24 stations (12 UrbanBackgroundStation, 9 UrbanTrafficStation and 3 SuburbanStation), 1 municipality, 12 pollutants and 9,072 measurements (378 rows of the sample x 24 hours). 71 aq:measuresPollutant triples, as before.
- "rdf/airquality-with-links.ttl" (Hands-on 5): 72,959 triples, the 72,936 above plus 23 owl:sameAs. Nothing else is different.
- The measurements come from 23 stations (station 55 has no hourly data). Station 11 is in the sample now because it measures NO, NO2 and NOx. 8,835 measurements have flag V and 237 have flag N.
- All the queries return results: 6 in "queries.sparql" and 9 in "queries-with-links.sparql".
- All the classes and properties used in the RDF are in the ontology, and every individual has a type and a label.

## 9. Checklists of HandsOn/Templates

Our self-assessments used the checklists of the slides. We checked the items of the templates in "HandsOn/Templates" too:

- Hands-on 1: all the items are the same as in our self-assessment, with other words.
- Hands-on 2: the template says "Defines individual URIs independently of class URIs". The URI of a class is .../ontology/airquality#Station and the URI of an individual is .../resource/Station/PlazaDeEspana. They are in different paths. The word Station in the path of the individuals separates the individuals of different classes, which is another item of the same template.
- Hands-on 3: the template is about the columns. Unique identifier that is not an auto-increased integer: STATION_ID, and in the hourly file STATION_ID + POLLUTANT + FECHA. Related to a class or property of the ontology: see the schema tables of "analysis.html". Trimmed and properly encoded: addresses trimmed, dates yyyy-mm-dd, pollutant columns true/false.
- Hands-on 4: the template asks for the .nt extension and N-Triples. We have "rdf/airquality.nt" with the same triples as the Turtle file. Readable URIs: see section 3. Correct datatypes: xsd:integer for altitude, hour and magnitude code, xsd:decimal for coordinates and values, xsd:date for dates, xsd:string for codes and flags, and the pollutant columns are only used to make aq:measuresPollutant triples, not as values.
- Hands-on 5: at least one owl:sameAs to another dataset: 23.

## 10. What is still not done

- The RDF has only a sample: 3 days and all the magnitudes. The full file would give about 1.9 million measurements.
- The meaning of each letter of the validation code is not in the documentation.
- The stations, the streets and BTX have no links.
- The domain is example.org, so the URIs cannot be resolved. Content negotiation is only a design.
- The differences between the two source files are still there, because we do not change the official data: stations 4, 54 and 60 have PM measurements that the stations file does not mark, station 4 is marked SO2 without SO2 measurements, and station 55 has no hourly data.
- The group leader prepared the changes and the other members take part by reviewing them in the pull request.
