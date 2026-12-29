# CSV to JSON ETL Pipeline Using Python

## Project Overview
A beginner-level ETL project that extracts employee records from a CSV file, cleans and transforms the data, and loads the processed records into a JSON file.

## ETL Workflow

1. **Extract:** Read employee records from a CSV file using `csv.DictReader()`.
2. **Clean:** Handle missing departments, empty salaries, and invalid salary values.
3. **Transform:** Convert salary values into integers, calculate annual salaries, and filter employees with valid salaries.
4. **Aggregate:** Calculate the total annual payroll.
5. **Load:** Export the transformed employee records into a JSON file using `json.dump()`.

## Technologies Used
- Python
- CSV
- JSON
- File Handling
- Exception Handling

## Input
`raw_employees.csv`

## Output
`final_employees.json`

## How to Run

```bash
python main.py
```

## Learning Outcomes
- Reading and writing CSV files.
- Reading and writing JSON files.
- Handling missing and invalid data.
- Implementing data cleaning and transformation.
- Building a basic ETL workflow.