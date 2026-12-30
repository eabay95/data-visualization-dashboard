# DataLens — Data Visualization Dashboard

An interactive data analytics dashboard that enables users
to explore, analyze, filter, and visualize CSV datasets
without writing code.

## Features

- CSV dataset upload and validation
- Dataset preview and schema inspection
- Descriptive statistics
- Missing-value and duplicate detection
- Correlation analysis
- IQR-based outlier detection engine
- Categorical, numerical, and text filtering
- Seven interactive Plotly chart types
- CSV and JSON dataset exports
- Statistical report exports
- HTML, PNG, SVG, JPEG, and PDF chart exports
- Automated backend unit tests

## Technology Stack

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- Kaleido
- unittest

## Installation

```bash
git clone https://github.com/eabay95/data-visualization-dashboard.git
cd data-visualization-dashboard

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

## Running the Application

```bash
streamlit run app.py
```

Open http://localhost:8501 in your browser.

Select the sample dataset or upload your own CSV file.

## Architecture

The application separates the dashboard interface from
data processing and visualization logic.

| Module | Responsibility |
|---|---|
| data_loader.py | CSV loading and validation |
| analyzer.py | Statistical analysis |
| visualizer.py | Interactive chart generation |
| filters.py | Dataset filtering and cleaning |
| exporter.py | Dataset, report, and chart exports |
| app.py | Streamlit user interface |

## Testing

```bash
python3 -m unittest discover -s tests -v
```

## Test Coverage

```bash
coverage run --source=src -m unittest discover -s tests -v
coverage report -m
```

## Limitations

- Input is limited to CSV datasets.
- Datasets are processed in memory.
- Static chart exports require compatible Chrome and Kaleido installations.
- Date filtering and outlier detection are available in the backend.

## Screenshots

### Dashboard Overview

![Overview](screenshots/overview.png)

### Data Visualizations

![Visualizations](screenshots/visualizations.png)

### Data Analysis

![Analysis Part 1](screenshots/analysis_1.png)
![Analysis Part 2](screenshots/analysis_2.png)

## Data Exports

![Exports](screenshots/exports.png)

## Author

Elias Abay