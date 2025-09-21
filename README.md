
# Weather ETL Pipeline with Airflow

This project implements an **ETL pipeline** orchestrated with **Apache Airflow**.  
It extracts weather data from the **OpenWeather API**, transforms it into tabular format, and loads it into both a **CSV file** and a **SQLite database** for analysis.  

----------

## Project Structure

WEATHER_ETL_PROJECT/  
├── airflow_env/               # Airflow environment configs  
├── configs/                      # Configuration files  
│   └── openweather.yaml       # API parameters and settings  
├── data/                      # Raw and processed data  
│   └── weather_data.csv  
├── db/                        # Local SQLite database  
│   └── weather.db  
├── src/                       # Source code  
│   ├── dags/                  # Airflow DAGs  
│   │   └── weather_etl_dag.py  
│   ├── etl/                   # ETL scripts  
│   │   ├── extraction.py  
│   │   ├── transformation.py  
│   │   └── loaders.py  
│   └── utils/                 # Utility modules  
│       ├── config_loader.py  
│       └── helpers.py  
├── .env                       # Airflow environment variables  
├── docker-compose.yaml         # Local Airflow + DB services  
├── requirements.txt            # Python dependencies  
├── .gitignore  
└── explain.md (optional)       # Design decisions & notes  

----------

## Environment Setup

1. **Configure Environment Variables**

Create a `.env` file at the root with:

```
AIRFLOW__WEBSERVER__SECRET_KEY=airflowsecret123
```

2. **Set OpenWeather API Key**

Add your API key inside  configs/openweather.yaml:

```
API_KEY:  "<your_api_key_here>"
CITY:  "<your_city>"
UNITS:  "<your_unit>"
```

3. **Install Dependencies**

For local execution:

```
pip install -r requirements.txt
```

Or bring up the full Airflow stack via Docker:

```
docker-compose up --build
```

----------

## Running the Pipeline

1. **Start Airflow**

Navigate to  http://localhost:8080  after running Docker or initializing Airflow locally.

2. **Trigger the DAG**

Enable and trigger weather_etl_dag.

2. **Check the Outputs**

- **CSV →** data/weather_data.csv
- **SQLite DB →** data/weather.db


----------

## Pipeline Overview

- **Extraction:** Calls the OpenWeather API and fetches weather metrics.
- **Transformation:** Cleans, normalizes, and prepares data for loading.
- **Loading:** Stores results into both a CSV file and SQLite database.
- **Orchestration:** Apache Airflow manages DAG scheduling and task execution.

----------

## Database Design

- **Table: weather_data**

| Column      | Type     | Description                   |
|-------------|----------|-------------------------------|
| city        | TEXT     | City name                     |
| temperature | FLOAT    | Current temperature (°C)      |
| humidity    | FLOAT    | Current humidity (%)          |
| pressure    | FLOAT    | Atmospheric pressure (hPa)    |
| wind_speed  | FLOAT    | Wind speed (m/s)              |
| timestamp   | DATETIME | Ingestion timestamp           |

----------

## Testing Locally

You can test individual ETL steps without Airflow:

```
# Run extraction
python src/etl/extraction.py

# Run transformation
python src/etl/transformation.py

# Run loading
python src/elt/loaders.py
```

For debugging, you can execute the full pipeline sequentially in Python before moving to Airflow orchestration.