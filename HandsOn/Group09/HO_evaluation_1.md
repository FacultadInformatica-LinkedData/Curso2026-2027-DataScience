# RDF Graph

- The RDF data does not follow the resource naming strategy defined in the analysis.
- URIs for individuals should be human-readable and meaningful; an auto-incremented integer does not satisfy this criterion.
- Leading and trailing whitespace is not trimmed from strings before generating RDF.
- Character encoding issues are not resolved.
- Individuals are missing human-readable labels (rdfs:label).
- Numeric values are not using the datatypes defined in the ontology.
