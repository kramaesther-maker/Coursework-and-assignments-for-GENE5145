# Question 4: Mammoth Relational Database Schema

Author: Esther Krama
Project: FormBio

## 1. Objective

Design a relational database to store genetic variants
identified in individual mammoths and their associated
gene effects, biological pathways and phenotypes.

The database should support comparisons between
individual mammoths while minimizing data duplication
and maintaining data integrity.

## 2. Database Design Assumptions

- Each specimen represents one individual mammoth.
- Multiple specimens from the same animal would
  require an additional animals table.
- All genomic coordinates are associated with a
  specified reference genome assembly.
- Variant positions use a 1-based coordinate system,
  consistent with VCF conventions.
- Gene start and end positions use 1-based inclusive
  coordinates.
- Each alternate allele is stored as a separate
  normalized variant record.
- Missing information is represented using NULL
  where appropriate.

## 3. Database Tables and Fields

### Table 1: specimens

Stores information about individual mammoths.

| Field | Data Type | Key |
|---|---|---|
| specimen_id | INTEGER | PK |
| specimen_name | VARCHAR | |
| species | VARCHAR | |
| sex | VARCHAR | |
| estimated_age_years | NUMERIC | |
| collection_location | VARCHAR | |
| sample_type | VARCHAR | |
| sequencing_method | VARCHAR | |

Purpose:
Identify individual mammoths and record relevant
biological and sequencing metadata.

### Table 2: variants

Stores unique genetic variants.

| Field | Data Type | Key |
|---|---|---|
| variant_id | INTEGER | PK |
| reference_genome | VARCHAR | |
| chromosome | VARCHAR | |
| position | BIGINT | |
| reference_allele | TEXT | |
| alternate_allele | TEXT | |
| variant_type | VARCHAR | |

Purpose:
Store each unique genetic variant independently
of the specimens in which it occurs.

Unique constraint:

reference_genome, chromosome, position,
reference_allele, alternate_allele

This constraint prevents duplicate records for
the same normalized genomic variant.

### Table 3: specimen_variants

Connects individual mammoths to genetic variants.

| Field | Data Type | Key |
|---|---|---|
| specimen_id | INTEGER | PK, FK |
| variant_id | INTEGER | PK, FK |
| genotype | VARCHAR | |
| read_depth | INTEGER | |
| genotype_quality | NUMERIC | |
| filter_status | VARCHAR | |

Composite Primary Key:
specimen_id, variant_id

Foreign Keys:
- specimen_id references specimens.specimen_id
- variant_id references variants.variant_id

Purpose:
Record the genotype and sequencing evidence for
each variant in each individual mammoth.

The linking table supports a many-to-many
relationship because one mammoth can carry
multiple variants and one variant can occur
in multiple mammoths.

### Table 4: genes

Stores gene information.

| Field | Data Type | Key |
|---|---|---|
| gene_id | VARCHAR | PK |
| gene_symbol | VARCHAR | |
| gene_name | VARCHAR | |
| reference_genome | VARCHAR | |
| chromosome | VARCHAR | |
| start_position | BIGINT | |
| end_position | BIGINT | |
| strand | CHAR(1) | |
| gene_description | TEXT | |

Purpose:
Store gene identifiers, genomic locations and
functional descriptions.

Gene identifiers must uniquely identify gene
records within the database. Assembly-specific
identifiers should be used when multiple genome
assemblies are included.

### Table 5: variant_annotations

Stores predicted effects of variants on genes
and transcripts.

| Field | Data Type | Key |
|---|---|---|
| annotation_id | INTEGER | PK |
| variant_id | INTEGER | FK |
| gene_id | VARCHAR | FK, Nullable |
| transcript_id | VARCHAR | Nullable |
| consequence | VARCHAR | |
| impact | VARCHAR | |
| coding_change | VARCHAR | Nullable |
| protein_change | VARCHAR | Nullable |
| annotation_source | VARCHAR | |
| annotation_version | VARCHAR | |

Foreign Keys:
- variant_id references variants.variant_id
- gene_id references genes.gene_id

Purpose:
Record predicted biological consequences of
genetic variants.

Examples of consequences include:

- Missense variant.
- Synonymous variant.
- Frameshift variant.
- Splice-site variant.
- Intergenic variant.

A single variant may affect multiple genes or
transcripts and therefore have multiple
annotation records.

The gene_id field is nullable to accommodate
intergenic variants without an assigned gene.

The annotation source and version are retained
to support reproducibility.

### Table 6: pathways

Stores biological pathway information.

| Field | Data Type | Key |
|---|---|---|
| pathway_id | VARCHAR | PK |
| pathway_name | VARCHAR | |
| pathway_description | TEXT | |
| pathway_source | VARCHAR | |

Purpose:
Store biological pathways associated with genes.

Examples include lipid metabolism, energy
metabolism and thermoregulation.

### Table 7: gene_pathways

Connects genes to associated biological pathways.

| Field | Data Type | Key |
|---|---|---|
| gene_id | VARCHAR | PK, FK |
| pathway_id | VARCHAR | PK, FK |

Composite Primary Key:
gene_id, pathway_id

Foreign Keys:
- gene_id references genes.gene_id
- pathway_id references pathways.pathway_id

Purpose:
Represent the many-to-many relationship between
genes and biological pathways.

### Table 8: phenotypes

Stores phenotypic trait information.

| Field | Data Type | Key |
|---|---|---|
| phenotype_id | VARCHAR | PK |
| phenotype_name | VARCHAR | |
| phenotype_description | TEXT | |
| phenotype_source | VARCHAR | |

Purpose:
Store phenotypic traits associated with genes.

Examples include hair growth, cold tolerance
and fat deposition.

### Table 9: gene_phenotypes

Connects genes to associated phenotypic traits.

| Field | Data Type | Key |
|---|---|---|
| gene_id | VARCHAR | PK, FK |
| phenotype_id | VARCHAR | PK, FK |
| evidence_source | TEXT | |
| evidence_species | VARCHAR | |
| evidence_type | VARCHAR | |

Composite Primary Key:
gene_id, phenotype_id

Foreign Keys:
- gene_id references genes.gene_id
- phenotype_id references phenotypes.phenotype_id

Purpose:
Record associations between genes and phenotypic
traits while documenting supporting evidence.

Evidence types may include direct observation,
experimental evidence, comparative inference
or computational prediction.

This basic design stores one summarized evidence
record per gene-phenotype association. A separate
evidence table could support multiple independent
evidence records in a future implementation.

## 4. Table Relationships

| Parent Table | Related Table | Relationship |
|---|---|---|
| specimens | specimen_variants | One-to-many |
| variants | specimen_variants | One-to-many |
| variants | variant_annotations | One-to-many |
| genes | variant_annotations | One-to-many |
| genes | gene_pathways | One-to-many |
| pathways | gene_pathways | One-to-many |
| genes | gene_phenotypes | One-to-many |
| phenotypes | gene_phenotypes | One-to-many |

The linking tables establish the following
many-to-many relationships:

- Specimens and variants.
- Genes and pathways.
- Genes and phenotypes.

## 5. Entity Relationship Diagram

```mermaid
erDiagram
    specimens ||--o{ specimen_variants : contains
    variants ||--o{ specimen_variants : occurs_in
    variants ||--o{ variant_annotations : has
    genes o|--o{ variant_annotations : affected_by
    genes ||--o{ gene_pathways : participates_in
    pathways ||--o{ gene_pathways : includes
    genes ||--o{ gene_phenotypes : associated_with
    phenotypes ||--o{ gene_phenotypes : associated_with
```

The diagram illustrates how primary and foreign
keys connect the nine database tables.

## 6. Data Integrity and Database Constraints

### Primary Keys

Primary keys uniquely identify each record.

Composite primary keys prevent duplicate
associations within the linking tables.

### Foreign Keys

Foreign keys ensure that associated records
reference valid specimens, variants, genes,
pathways or phenotypes.

Shared field names are used consistently
to simplify database joins.

### Variant Normalization

Variants should be normalized before insertion.

Equivalent representations of the same variant
should not be stored as separate records.

Multiallelic variants should be separated while
preserving the correct allele-specific genotype
information.

### Genotype Quality

Genotype information may include:

- 0/0: Homozygous reference.
- 0/1: Heterozygous alternate.
- 1/1: Homozygous alternate.
- ./.: Missing genotype.

These examples assume diploid, biallelic variants.

A missing genotype or absent database record must
not automatically be interpreted as a confirmed
reference genotype.

Read depth and genotype quality should be
nonnegative when available.

### Genomic Coordinates

Variant positions must be greater than zero.

Gene start positions must be greater than zero,
and end positions must not precede start positions.

Chromosome names and reference genome identifiers
must be standardized before data integration.

### Annotation Evidence

Predicted gene effects should be distinguished
from experimentally validated effects.

Gene-phenotype associations inferred from related
species, such as elephants, should not be treated
as direct evidence of mammoth phenotypes.

## 7. Database Design Justification

A relational database was selected because the
data contain structured entities with clearly
defined relationships.

Separating specimens, variants and annotations
reduces unnecessary duplication.

For example, if the same variant occurs in
multiple mammoths, the variant is stored once
in the variants table. Individual genotypes
are recorded in the specimen_variants table.

This approach improves consistency and supports
efficient comparisons between individuals.

PostgreSQL would be a suitable implementation
for a large dataset because it supports
relational constraints, indexing and complex
queries.

SQLite could be considered for a smaller
prototype database.

## 8. Expected Applications

The database could support queries to:

- Identify genetic variants in a selected mammoth.
- Compare shared and unique variants across animals.
- Identify genes affected by genetic variants.
- Retrieve predicted high-impact variants.
- Identify biological pathways associated with
  affected genes.
- Investigate gene-phenotype associations.
- Explore candidate genetic adaptations associated
  with cold tolerance, hair growth and fat metabolism.

These applications represent proposed analytical
capabilities rather than completed research results.

## 9. Limitations and Future Improvements

- No actual mammoth sequencing dataset was provided.
- The database schema has not been implemented
  or populated.
- Ancient DNA degradation and sequencing errors
  may affect genotype reliability.
- Reference genome selection may introduce bias.
- Predicted variant effects may require independent
  validation.
- Gene annotations derived from related species
  may not accurately represent mammoth biology.
- Structural variants may require additional
  fields for genomic intervals and breakpoints.
- Multiple specimens per animal would require
  separate animal and specimen tables.
- Additional indexes could improve query performance
  for large genomic datasets.
- A separate evidence table could support multiple
  sources for individual gene-phenotype associations.

## 10. Conclusion

The proposed relational database contains nine
tables that organize mammoth genetic variants,
individual genotypes and biological annotations.

Primary keys, foreign keys, composite keys and
uniqueness constraints support data integrity
and reduce unnecessary duplication.

The schema provides a structured foundation for
comparative mammoth genomics and investigation
of potential genetic adaptations.
