# Hands-on assignment 3 – Self assessment

## Checklist

**Every resource described in the CSV file:**

- [x] Has a unique identifier in a column (not an auto-increased integer)
- [x] Is related to a class in the ontology

**Every class in the ontology:**

- [x] Is related to a resource described in the CSV file

**Every column in the CSV file:**

- [x] Is trimmed
- [x] Is properly encoded (e.g., dates, booleans)
- [ ] Is related to a property in the ontology

**Every property in the ontology:**

- [x] Is related to a column in the CSV file

## Comments on the self-assessment

The district-code columns are used for `pv:enDistrito`, and `TOTAL_ELEM` is used for `pv:numeroElementos`. Some source columns are retained without being mapped. `Instalacion` is the superclass of `Parque` and `AreaCanina`, the classes assigned directly to the installation rows.
