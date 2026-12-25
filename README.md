# csv-tidy

A tiny dependency-free Python CLI to clean and normalize CSV files.

## Features

- Trims whitespace around every cell
- Normalizes column headers (lowercase, underscores, unique names)
- Drops completely empty rows
- Optionally removes duplicate rows

## Requirements

Python 3.9+ (standard library only)

## Usage

```bash
python csv_tidy.py examples/sample.csv
python csv_tidy.py examples/sample.csv -o clean.csv --dedupe
```

### Example

Input (`examples/sample.csv`):

```csv
 Name , Age , City 
 Alice , 30 , New York 
 Bob , 25 , London 

 Alice , 30 , New York 
```

Output (`python csv_tidy.py examples/sample.csv --dedupe`):

```csv
name,age,city
Alice,30,New York
Bob,25,London
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## License

MIT
