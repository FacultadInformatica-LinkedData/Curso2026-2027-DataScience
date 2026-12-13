# Hands-on assignment 4 – Self assessment

## Checklist

**Every RDF file:**

- [x] Uses the .nt extension
- [x] Is serialized in the N-Triples format
- [x] Follows the resource naming strategy
- [x] Uses class and property URIs that are the same as those used in the ontology

**Every URI in the RDF files:**

- [x] Is readable and has meaning: individual URIs combine the park name, neighborhood or district name with its original PK, ID or municipal code
- [x] Is not encoded as a string
- [x] Has no redundant double slash in its path (the // in https:// is the scheme separator)

**Every individual in the RDF files:**

- [x] Has a label
- [x] Has a type

**Every value in the RDF files:**

- [x] Is trimmed
- [x] Is properly encoded
- [x] Includes a language tag or datatype
- [x] Uses the correct datatype

## Comments on the self-assessment

We regenerated the N-Triples graph with Morph-KGC from the two cleaned CSV files. The mappings share `mappings/uri_functions.py` to normalize the names in individual URIs. For regeneration, include both RML files and set `udfs=mappings/uri_functions.py` in the `[CONFIGURATION]` section of the Morph-KGC configuration. Run it from the group directory so the CSV paths resolve.

We ran the four queries in `rdf/queries.sparql` separately against `rdf/paseoverde.nt`. The graph contains 1,115 triples, 208 parks and gardens, 113 dog areas and 21 districts. The Barajas query returns four parks and two dog areas. All district links resolve to declared districts. Three parks retain no district link because their district code could not be established.
