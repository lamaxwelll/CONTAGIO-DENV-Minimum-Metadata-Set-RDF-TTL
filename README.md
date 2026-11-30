# CONTAGIO arboviral study metadata elements in RDF TTL
This repository publishes the minimal metadata elements for describing dengue virus (DENV) natural history studies (DENV serotypes 1 to 4) as RDF Turtle. The repo includes SKOS mappings to existing standards, SHACL shapes for validation and a worked HealthDCAT-AP Release 8 example. 

The objective of this work is to establish a FAIR-by-design minimum metadata set that lets cohort datasets be found, assessed and reused across studies and catalogues.

This GitHub Repo relates to Cohorts Network to be Activated Globally in Outbreaks (CONTAGIO) Deliverable 2.5 and Task 2.3 (machine-readable metadata).

## Background
Participant-level data from DENV-related studies can be difficult to harmonise and reuse because of the complex forms of measurement error that affect DENV and other arboviral studies, including correlated sources of measurement error and cross-reactivity concerns.

Study registries, data repositories and health data catalogues describe studies differently, and the details a reuser needs first (which pathogens, which tests, which case definitions, who holds the data) are usually buried in protocols or papers. Machine-actionable metadata makes those details queryable and comparable without opening every study's documentation.

For compatibility with the European Health Data Space (Regulation (EU) 2025/327), each element is serialised with a property from HealthDCAT-AP Release 8, the health profile used by the HealthData@EU Dataset Catalogue, DCAT-AP 3.0.1, W3C DCAT 3 or DCMI Metadata Terms (Dublin Core).

## How the elements were derived
> This release contains the metadata elements identified through a review of the literature and an expert consultation. The element set will be supplemented with additional metadata elements arising from the forthcoming Delphi survey. Those elements will be added in a later release, and the mappings and SHACL shapes in this repository will be extended accordingly.

The literature review compared metadata standards and common data elements used in infectious disease, clinical and cohort research (among them HealthDCAT-AP, DataCite, CDISC CDASH, MIABIS and the WHO dengue guidelines). The expert consultation then sorted 52 candidate elements into two groups. The 25 elements in this release were judged essential and are required without consensus rating (column "For Delphi" = 0 in the source spreadsheet). The other 27 elements are being rated in a modified Delphi survey and are not included here. The source spreadsheet does not record, per element, whether an element came from the literature review or from the expert consultation, so all 25 are attributed to both.

## Repository structure

```
contagio-arbo-metadata/
├── README.md
├── CHANGELOG.md
├── CITATION.cff
├── mapping/
│   └── element-mapping.csv              one row per element
├── ttl/
│   ├── contagio-elements.ttl            element list and mappings to standards
│   ├── contagio-shapes.ttl              SHACL validation rules
│   ├── contagio-terms.ttl               CONTAGIO project terms and value lists
│   └── elements/                        one self-contained file per element
│       ├── 1.1-study_title.ttl
│       ├── ...
│       └── 12.15-healthdcatap_health_theme.ttl
├── examples/
│   └── contagio-example-dataset.ttl     HealthDCAT-AP R8 record using all 25 elements
├── docs/
│   ├── mapping-methods.md
│   └── terminology-verification.md
├── scripts/
│   └── validate.py
└── .github/
    └── workflows/
        └── validate.yml
```

The three files in `ttl/` are the authoritative release and hold every element:

- `contagio-elements.ttl` lists the 25 elements as a SKOS concept scheme, with each element's label, definition, item number and domain, and its mapping to the standard property it is published with.
- `contagio-shapes.ttl` holds the SHACL rules that a dataset record must meet: which elements are required, the expected formats and value lists, and which problems are reported as violations or warnings. It is kept separate because validators load rules apart from the data they check.
- `contagio-terms.ttl` defines the three CONTAGIO properties (`proj:inclusionCriteria`, `proj:exclusionCriteria`, `proj:caseDefinitionScheme`) and the four value lists (NAAT method, case status, dataset type, health theme). It is the file the project namespace will resolve to once registered.

The files in `ttl/elements/` repeat the same content one element at a time. Each contains the element description, its validation rule, any value list it uses and a short usage example, so that a single element can be reviewed, linked or discussed on its own. They are generated from the same source as the three aggregate files and are not loaded by the validation script. If an element changes, update both copies.

## Standards and namespaces used

| Prefix | Namespace IRI | Standard | Official link |
|---|---|---|---|
| `healthdcatap:` | `http://healthdataportal.eu/ns/health#` | HealthDCAT-AP Release 8 (provisional namespace) | [Specification](https://data.health.europa.eu/healthdcat-ap/releases/release-8/), [repository](https://code.europa.eu/healthdataeu/healthdcat-ap/-/tree/main/public/releases/release-8) |
| `dcatap:` | `http://data.europa.eu/r5r/` | DCAT-AP 3.0.1 | [Specification](https://semiceu.github.io/DCAT-AP/releases/3.0.1/), [SHACL](https://github.com/SEMICeu/DCAT-AP/tree/master/releases/3.0.1/html/shacl) |
| `dcat:` | `http://www.w3.org/ns/dcat#` | W3C DCAT Version 3 | [W3C Recommendation](https://www.w3.org/TR/vocab-dcat-3/) |
| `dct:` | `http://purl.org/dc/terms/` | DCMI Metadata Terms | [DCMI](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/) |
| `adms:` | `http://www.w3.org/ns/adms#` | Asset Description Metadata Schema | [W3C ADMS](https://www.w3.org/TR/vocab-adms/) |
| `prov:` | `http://www.w3.org/ns/prov#` | PROV-O | [W3C PROV-O](https://www.w3.org/TR/prov-o/) |
| `csvw:` | `http://www.w3.org/ns/csvw#` | CSV on the Web | [W3C CSVW](https://www.w3.org/TR/tabular-metadata/) |
| `skos:` | `http://www.w3.org/2004/02/skos/core#` | SKOS | [W3C SKOS](https://www.w3.org/TR/skos-reference/) |
| `sh:` | `http://www.w3.org/ns/shacl#` | SHACL | [W3C SHACL](https://www.w3.org/TR/shacl/) |
| `foaf:`, `vcard:`, `cv:` | as in the prefix block | Agents and contact points | [FOAF](http://xmlns.com/foaf/spec/), [vCard](https://www.w3.org/TR/vcard-rdf/), [SEMIC Core Vocabularies](https://github.com/SEMICeu) |
| `dpv:`, `dpv-pd:` | `https://w3id.org/dpv#`, `https://w3id.org/dpv/dpv-pd#` | Data Privacy Vocabulary | [DPV](https://w3id.org/dpv) |
| `schema:` | `https://schema.org/` | schema.org (funder only) | [schema:funder](https://schema.org/funder) |
| `proj:` | `https://w3id.org/contagio/terms#` | CONTAGIO project terms (placeholder, not yet registered) | this repository |

Value vocabularies: EU Vocabularies authority tables ([country](http://publications.europa.eu/resource/authority/country), [access right](http://publications.europa.eu/resource/authority/access-right), [data theme](http://publications.europa.eu/resource/authority/data-theme)), the HealthDCAT-AP Release 8 codelists (health categories, health themes, publisher types), the HealthDCAT-AP health-activity codelist, [NCBI Taxonomy](https://www.ncbi.nlm.nih.gov/taxonomy) as OBO PURLs, [LOINC](https://loinc.org/), [SNOMED CT](https://browser.ihtsdotools.org/), [OBI](http://obi-ontology.org/) and [NCIT](https://www.ebi.ac.uk/ols4/ontologies/ncit) (mapping targets only), [ROR](https://ror.org/), [ORCID](https://orcid.org/) and the [INSPIRE responsible party role](https://inspire.ec.europa.eu/metadata-codelist/ResponsiblePartyRole) list.

## Element overview

Mapping relations: exactMatch 2, closeMatch 9, broadMatch 6, relatedMatch 5, project term 3. Full details, ranges and notes are in [mapping/element-mapping.csv](mapping/element-mapping.csv).

| ID | Element | Mapped predicate | Relation | Standard |
|---|---|---|---|---|
| 1.1 | `study_title` | `dct:title` | skos:closeMatch | DCMI Metadata Terms |
| 1.2 | `study_id_doi` | `dct:relation` | skos:broadMatch | DCMI Metadata Terms |
| 1.3 | `study_registry_id` | `dct:relation` | skos:broadMatch | DCMI Metadata Terms |
| 1.4 | `target_arboviruses` | `dct:subject` | skos:broadMatch | DCMI Metadata Terms; NCBI Taxonomy (values) |
| 1.7 | `countries_of_conduct` | `dct:spatial` | skos:closeMatch | DCMI Metadata Terms; EU country NAL (values) |
| 1.8 | `study_start_date` | `dct:temporal / dcat:startDate` | skos:closeMatch | DCMI Metadata Terms; W3C DCAT 3 |
| 1.9 | `study_end_date` | `dct:temporal / dcat:endDate` | skos:closeMatch | DCMI Metadata Terms; W3C DCAT 3 |
| 1.12 | `study_population_size_enrolled` | `healthdcatap:numberOfUniqueIndividuals` | skos:closeMatch | HealthDCAT-AP Release 8 |
| 2.11 | `enrolment_inclusion_criteria_met` | `proj:inclusionCriteria` | project term (skos:broadMatch healthdcatap:populationCoverage) | Project term (CONTAGIO) |
| 2.12 | `enrolment_exclusion_criteria` | `proj:exclusionCriteria` | project term (skos:broadMatch healthdcatap:populationCoverage) | Project term (CONTAGIO) |
| 5.2 | `naat_performed` | `csvw:column (via healthdcatap:hasVariables)` | skos:relatedMatch | HealthDCAT-AP Release 8 (hasVariables); W3C CSVW |
| 5.3 | `naat_method` | `csvw:column (via healthdcatap:hasVariables)` | skos:relatedMatch | HealthDCAT-AP Release 8 (hasVariables); W3C CSVW |
| 5.6 | `serology_igm_performed` | `csvw:column (via healthdcatap:hasVariables)` | skos:relatedMatch | HealthDCAT-AP Release 8 (hasVariables); W3C CSVW |
| 5.8 | `serology_igg_performed` | `csvw:column (via healthdcatap:hasVariables)` | skos:relatedMatch | HealthDCAT-AP Release 8 (hasVariables); W3C CSVW |
| 5.10 | `ns1_rdt_performed` | `csvw:column (via healthdcatap:hasVariables)` | skos:relatedMatch | HealthDCAT-AP Release 8 (hasVariables); W3C CSVW |
| 7.2 | `case_status_definitions` | `proj:caseDefinitionScheme` | project term (skos:broadMatch dct:conformsTo) | Project term (CONTAGIO); SKOS |
| 12.1 | `study_doi` | `adms:identifier` | skos:broadMatch | DCAT-AP 3.0.1 (ADMS) |
| 12.2 | `dataset_landing_page_url` | `dcat:landingPage` | skos:exactMatch | W3C DCAT 3; DCAT-AP 3.0.1 |
| 12.3 | `clinicaltrials_gov_id` | `dct:relation` | skos:broadMatch | DCMI Metadata Terms |
| 12.4 | `who_ictrp_id` | `dct:relation` | skos:broadMatch | DCMI Metadata Terms |
| 12.5 | `lead_institution_ror_id` | `dct:creator` | skos:closeMatch | DCMI Metadata Terms; ROR (values) |
| 12.6 | `principal_investigator_orcid` | `prov:qualifiedAttribution (dcat:hadRole principalInvestigator)` | skos:closeMatch | DCAT-AP 3.0.1; W3C PROV-O; INSPIRE Responsible Party Role (values) |
| 12.8 | `funder_name` | `schema:funder / foaf:name` | skos:closeMatch | schema.org |
| 12.14 | `healthdcatap_dataset_type` | `prov:wasGeneratedBy / dct:type (health-activity codelist)` | skos:closeMatch | HealthDCAT-AP Release 8; W3C PROV-O |
| 12.15 | `healthdcatap_health_theme` | `healthdcatap:healthTheme` | skos:exactMatch | HealthDCAT-AP Release 8 |

Four modelling decisions shape the table. Study-level elements are serialised on the `dcat:Dataset`, because the dataset record is the unit that HealthDCAT-AP catalogues harvest. Participant-level elements (the five "test performed" and method items) are not dataset properties at all: they are declared as columns of the dataset's variable dictionary (`healthdcatap:hasVariables`, CSVW), which is how HealthDCAT-AP describes variables. Registry and protocol identifiers identify the study rather than the dataset, so they are linked as related resources (`dct:relation`) rather than as dataset identifiers. The dataset type (12.14) follows Release 8 in recording the production context (clinical trial, cohort, registry, biobank) as the `dct:type` of the `prov:Activity` that generated the dataset, alongside the mandatory health category.

## How to use the files

Load the files with rdflib (Python):

```python
from rdflib import Graph

g = Graph()
g.parse("ttl/contagio-elements.ttl")
g.parse("ttl/contagio-terms.ttl")
for s, label in g.query("""
    PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
    SELECT ?s ?label WHERE { ?s skos:inScheme <https://w3id.org/contagio/terms#MetadataElementScheme> ;
                                skos:prefLabel ?label }"""):
    print(s, label)
```

With Apache Jena, check syntax with `riot --validate ttl/*.ttl ttl/elements/*.ttl examples/*.ttl` and validate with `shacl validate --shapes ttl/contagio-shapes.ttl --data examples/contagio-example-dataset.ttl`.

Validate with pySHACL through the bundled script, which parses every Turtle file, runs the CONTAGIO shapes against the example and exits non-zero on any violation:

```bash
pip install rdflib pyshacl
python scripts/validate.py
# optionally add the official DCAT-AP 3.0.1 shapes
python scripts/validate.py --extra-shapes path/to/shapes.ttl path/to/range.ttl
```

The CONTAGIO shapes add constraints to HealthDCAT-AP; they do not replace it. To check a record against the profile itself, submit it to the HealthDCAT-AP Release 8 validator (HealthData@EU configuration on the EU Interoperability Test Bed). Three points from the implementation guide apply:

1. Submit a dataset-level graph (Dataset, Distributions, DataService, Agents, variables). With the DCAT 2 ontology loaded, `dcat:Catalog` is a subclass of `dcat:Dataset`, so a catalogue node would be checked against every Dataset shape, including the CONTAGIO ones. Validate the catalogue record separately against DCAT-AP 3.0.1.
2. Choose the validation type that matches `dct:accessRights`: `public`, `restricted` or `non-public`. The example is `non-public`.
3. Personal-data categories must use the legacy `https://w3id.org/dpv/dpv-pd#` namespace, and the DCAT-AP 3.0.1 checksum-algorithm shape has a known http/https defect.

## Known limitations and open issues
Turtle serialisation and SHACL shapes were drafted with AI assistance and checked against the official specifications and validators.

Validation status. The example has not been run through the HealthDCAT-AP Release 8 validator, because the Release 8 shapes could not be retrieved in the build environment. Against the official DCAT-AP 3.0.1 SHACL, with the EU codelist entries emulated locally, the only remaining violation is on the publisher's `dct:type`: HealthDCAT-AP Release 8 requires a value from its own publisher-type codelist and allows at most one, while DCAT-AP expects the ADMS publisher-type list. The HealthDCAT-AP reference example shows the same conflict.

Test-performed flags. Neither LOINC nor SNOMED CT has a code meaning "test performed". The five participant-level elements are therefore linked to the test and procedure codes with `skos:relatedMatch`, and the variable columns carry no `csvw:propertyUrl`, which in CSVW names the predicate for cell values rather than a test.

Gaps in existing standards. No class exists in OBI, NCIT or EFO for CRISPR-based detection (SHERLOCK, DETECTR), reverse-transcription LAMP, a generic NAAT with a general definition, or conventional (end-point) RT-PCR as distinct from real-time RT-PCR. These could be requested on the OBI issue tracker but we have not yet made this request (https://github.com/obi-ontology/obi/issues).

Personal-data dataset type. TEHDAS2 D5.1 advises `dct:type` PERSONAL_DATA, but the concept does not exist in the EU dataset-type table (version 20260923-0), while the Release 8 non-public shapes require a `dct:type`. The example uses STATISTICAL, as the official Release 8 example does, and signals personal data through NON_PUBLIC access rights, `dpv:hasPersonalData` and `healthdcatap:hdab`.

Overlapping elements. Element 1.3 (study registry ID) overlaps with 12.3 (ClinicalTrials.gov ID) and 12.4 (WHO ICTRP ID), and element 1.2 (study DOI or persistent identifier) sits close to 12.1 (dataset DOI). One registry URL satisfies 1.3 together with 12.3 or 12.4.

Answers that are not values. Several elements allow "not available" or "not registered" answers. RDF has no standard way to record a reason for absence, so these answers are expressed by leaving the property out, and the corresponding shapes report a Warning rather than a Violation.

Project namespace. Three properties (`proj:inclusionCriteria`, `proj:exclusionCriteria`, `proj:caseDefinitionScheme`) and four value schemes use `https://w3id.org/contagio/terms#`, which is a placeholder until a w3id.org redirect is registered.

Carried over from the HealthDCAT-AP implementation guide. The `healthdcatap:` namespace is provisional and does not dereference; Release 8 is a draft specification; and asserting range classes on EU authority IRIs adds triples about resources this project does not own.

## How to cite
Please cite the archived release:
> Maxwell L. CONTAGIO arboviral study metadata elements in RDF, version 1.0. Zenodo; 2026. doi:TBD

## Licence
Metadata, Turtle files and documentation licensed under CC BY 4.0. 
Scripts and workflow licensed under Apache-2.0

## Contributors and contact
Lauren Maxwell, Heidelberger Institut für Global Health, Universitätsklinikum Heidelberg, and Ecraid Foundation: lauren.maxwell.us@gmail.com

## Funding
This project was conducted as part of the Cohorts Network to be Activated Globally in Outbreaks (CONTAGIO) project which receives funding from the European Union’s Horizon Europe programme under grant agreement 101137283 and the BE READY European Partnership for Pandemic Preparedness, which is co funded by the European Commission and Member States under the Horizon Europe Programme (Grant Agreement 101226682).

## Corrections

Please submit questions and corrections to mappings as GitHub issues.


