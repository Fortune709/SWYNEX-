# Swynex Bioinformatics Internship — Task 01

## Project summary
This is a reproducible practice workflow using the supplied synthetic gene-expression counts. The required task output is data provenance, supported by a working input-to-output workflow and three validation cases.

## Files
- `practice-data.csv` — original supplied synthetic input; unchanged.
- `data-dictionary.csv` — supplied field definitions.
- `process_data.py` — validation and processing script.
- `working-output.csv` — output retaining all original fields plus `normalized_count_per_million`.
- `validation-template.csv` — completed three-case validation record.
- `validation-test-log.txt` — readable log from executed normal, empty-input, and invalid-count tests.
- `DATA_PROVENANCE.md` — dataset origin, status, processing history, and limitations.

## Requirements
Python 3.9+ and pandas.

Run from this folder:
```bash
python -m pip install pandas
python process_data.py
```
Expected console message:
`PASS: validated 160 rows; wrote working-output.csv`

## Workflow
1. Keep the supplied `practice-data.csv` unchanged.
2. Read identifier fields as text.
3. Validate the required schema and documented constraints.
4. Calculate `normalized_count_per_million = raw_count / library_size * 1,000,000`, rounded to six decimal places.
5. Write `working-output.csv`.
6. Record normal, empty-input, and constraint-violation validation cases in `validation-template.csv`; the executed evidence is in `validation-test-log.txt`.

## Validation rules
- Required columns must be present in the specified order.
- Required fields must not be missing or blank.
- `condition` must be `control` or `comparison`.
- `raw_count` and `library_size` must be whole-number, non-negative values.
- `library_size` must be greater than zero.
- `sample_id` values must be unique.
- Empty input is rejected.

## Observed input profile
- 160 rows and 5 columns.
- 85 `control` records and 75 `comparison` records.
- No missing values detected in the supplied rows.
- No duplicate `sample_id` values detected.
- `raw_count` range: 45–4,928.
- `library_size` range: 101,710–496,988.

## Assumptions and limitations
The supplied data are fictional synthetic practice values. The added per-million scaling field is a transparent arithmetic transformation only. This workflow does not perform differential-expression testing, statistical inference, gene annotation, or biological interpretation. Results must not be treated as validated experimental or clinical evidence.

## Reproducibility
The script uses relative paths and does not access online services, external accounts, or production systems. Re-run `process_data.py` to regenerate the output from the preserved input.
