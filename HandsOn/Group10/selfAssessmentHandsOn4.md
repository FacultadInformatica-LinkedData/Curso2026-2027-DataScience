# Hands-on assignment 4 – Self-assessment

**Group:** Group10  
**Dataset:** Relación de monumentos de Castilla y León (`csv/relacion-monumentos-updated.csv`)  
**Ontology:** `Ontology/monuments.ttl` (`http://www.monumentoscyl.es/ontology/monuments#`)  
**Mapping Engine:** Morph-KGC + RDFLib (Turtle serialization)

## Deliverables

- `mappings/mapping.rml`: RML mapping rules generated from YARRRML.
- `mappings/mapping.yml`: YARRRML declarative mapping specification.
- `rdf/monuments.ttl`: Generated RDF Knowledge Graph in Turtle syntax (1,378 monuments and related administrative/categorical entities).
- `rdf/queries.sparql`: SPARQL queries verifying graph integrity and application requirements (`R1`–`R4`).
- `selfAssessmentHandsOn4.md`: This self-assessment report.

## Checklist

### Every RDF file:
- [x] Uses the `.ttl` extension (`rdf/monuments.ttl`)
- [x] Is serialized in the Turtle format
- [x] Follows the resource naming strategy (`http://www.monumentoscyl.es/resource/<class>/<id-or-slug>`)
- [x] Uses class and property URIs that are the same as those used in the ontology (`mon:Monument`, `mon:MonumentType`, `mon:Classification`, `mon:ConstructionType`, `mon:HistoricalPeriod`, `mon:Province`, `mon:Municipality`, `mon:Locality`, and all corresponding object/datatype properties)

### Every URI in the RDF files:
- [x] Is "readable" and has some meaning (uses catalog IDs for monuments and normalized CamelCase slugs without accents or URL-encoded spaces for categories and administrative divisions; disambiguates homonymous localities such as `Medinaceli_Centro` and `BayubasDeAbajo_Centro`)
- [x] Is not encoded as a string
- [x] Does not contain a double slash (i.e., `//`, beyond the `http://` scheme)

### Every individual in the RDF files:
- [x] Has a label (`rdfs:label`) with the name of the individual (preserving original Spanish spelling and accents with `@es`)
- [x] Has a type (`rdf:type`)

### Every value in the RDF files:
- [x] Is trimmed (no leading, trailing, or duplicate whitespace)
- [x] Is properly encoded (coordinates as decimal numbers, Spanish postal codes preserved as 5-character strings with leading zeros, multi-valued fields split by `|` into separate RDF triples)
- [x] Includes its datatype
- [x] Uses the correct datatype (`xsd:integer` for `mon:identifier`, `xsd:decimal` for `mon:latitude` and `mon:longitude`, `xsd:string` for `mon:name`, `mon:bicIdentifier`, `mon:streetAddress`, and `mon:postalCode`, and `rdf:langString` `@es` for `rdfs:label` and `mon:description`)