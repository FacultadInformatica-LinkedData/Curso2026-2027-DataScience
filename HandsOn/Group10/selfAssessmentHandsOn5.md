# Hands-on assignment 5 – Self assessment

**Group:** Group10
**Dataset:** Relación de monumentos de Castilla y León

## Checklist

**Every RDF file:**

- [x] Contains at least one owl:sameAs property

**Every owl:sameAs property:**

- [x] Links a resource in the dataset with another resource in an external dataset

**The SPARQL file:**

- [x] Includes at least 1 query
- [x] Contains queries that retrieve the data that would be needed in the application

**Every SPARQL query:**

- [x] Makes use of the ontology
- [x] Returns a non-empty result
- [x] Makes use of the owl:sameAs links

## Comments on the self-assessment

- The classes whose instances can be linked are `mon:Province`, `mon:Municipality` and `mon:Locality`, and the external dataset used is Wikidata. The RDF file has 1,263 `owl:sameAs` links: 9 provinces (all of them), 583 of the 590 municipalities and 671 of the 754 localities.
- The links were obtained by matching the Spanish label of each entity with the labels of Wikidata entities located in the same province of Castilla y León. A link is only created when there is exactly one candidate, so ambiguous cases were left unlinked. For municipalities the Wikidata item is the municipality itself, and for localities it is the population entity. The 7 municipalities without a link are listed by the last query of the SPARQL file.
- The files in `lodrefine` describe the reconciliation steps (Wikidata reconciliation service and a new column with the Wikidata URI) for each of the three tables. The CSV files `*-with-links.csv` include the new `wikidata` column, and the monuments are linked to Wikidata through their province, municipality and locality.
- Every query uses the ontology and the `owl:sameAs` links. The last one (Q6) is a check query that uses them negatively, to list the municipalities that have no link.
