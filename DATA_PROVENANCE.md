# Data provenance

## Dataset identity
- Dataset: `practice-data.csv`
- Provider/source: supplied by Swynex Technologies as part of the Bioinformatics Internship, Curriculum V2 / Task 01.
- Data status: synthetic fictional practice data, not a real biological experiment, client dataset, or patient dataset.
- Access/licensing note: this task brief directs the trainee to use the supplied synthetic counts and document provenance. No third-party licensed dataset was downloaded or incorporated. The task title says “Select licensed dataset,” but the assignment and learning guide specifically identify `practice-data.csv` as the required supplied practice input.
- Original file: preserved unchanged in this submission as `practice-data.csv`.

## Input structure
The supplied file contains 160 records and five fields:
- `sample_id`: synthetic identifier; preserve as text.
- `gene_id`: synthetic identifier; preserve as text.
- `condition`: fictional practice value (`control` or `comparison`).
- `raw_count`: fictional raw count.
- `library_size`: fictional library size.

Definitions are taken from the supplied `data-dictionary.csv`. The values and units are fictional practice values; no biological interpretation should be inferred.

## Processing provenance
- Working script: `process_data.py`.
- Working output: `working-output.csv`.
- Original fields are retained. One derived field, `normalized_count_per_million`, is appended.
- Formula: `raw_count / library_size * 1,000,000`, rounded to six decimal places.
- This is a simple per-library scaling calculation for practice and is not a substitute for a validated differential-expression workflow.

## Integrity and limitations
- The original supplied input is not overwritten.
- Identifiers are read as text to preserve their exact form.
- Required fields, missing values, allowed condition labels, numeric count fields, non-negative counts, positive library sizes, and unique sample IDs are checked.
- The data are synthetic. They cannot support clinical, diagnostic, experimental, or biological conclusions.
- No external dataset, patient information, credentials, or confidential records are included.
