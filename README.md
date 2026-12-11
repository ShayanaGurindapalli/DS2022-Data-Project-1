# Data Project 1: Build Your Own Containerized ETL Pipeline
# Penguins ETL Pipeline

A containerized ETL pipeline that reads Palmer Penguins measurements from a CSV, removes duplicate rows and rows with a missing body mass, converts body mass from grams to kilograms, and saves the cleaned data to a CSV file.

![Architecture diagram](assets/Penguins_ETL_Pipeline_Architecture.png)

## Data source

Palmer Penguins dataset (Gorman, Williams & Fraser, 2014; Horst, Hill & Gorman, 2020): <https://allisonhorst.github.io/palmerpenguins/> & License: <https://allisonhorst.github.io/palmerpenguins/LICENSE.html>.
`data/penguins_sample.csv` is a small fixed sample of this dataset.

## Build, run, and test

Run from the repository root. Docker is the only requirement.

```bash
docker build -t penguins-etl .
docker run --rm -v "$(pwd)/output:/app/output" penguins-etl
docker run --rm penguins-etl pytest
```

(On Windows PowerShell, use `${PWD}` instead of `$(pwd)`.)

## Configuration

None required.

## Output

Results are saved to `output/penguins_results.csv` on your computer (the `output/` folder is mounted into the container). Example of the expected result:

```
species,island,bill_length_mm,bill_depth_mm,flipper_length_mm,body_mass_g,sex,year,body_mass_kg
Adelie,Torgersen,39.1,18.7,181.0,3750.0,male,2007,3.75
Adelie,Torgersen,39.5,17.4,186.0,3800.0,female,2007,3.8
Adelie,Torgersen,40.3,18.0,195.0,3250.0,female,2007,3.25
```

## Credits

Data: Palmer Penguins (see above). Code: Python, pandas, and pytest.
