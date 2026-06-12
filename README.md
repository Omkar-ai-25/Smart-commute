# SmartCommute AI Dashboard

SmartCommute is a production-style Django and machine learning project for predicting ride fares and surge conditions before a user books a ride. It combines data science, model training, SQL persistence, REST APIs, and a polished dashboard into one portfolio-ready application.

<table>
<tr>
<td width="72%" valign="top">

## What SmartCommute Does

- Predicts ride fare before booking.
- Predicts traffic surge vs. normal conditions.
- Persists predictions in SQLite for analytics.
- Auto-loads saved ML artifacts from `ml/artifacts/`.
- Renders a clean dashboard with charts and history.

</td>
<td width="28%" valign="top">

## About

- **Role:** Data Scientist / ML Engineer
- **Domain:** Ride pricing and surge prediction
- **Backend:** Django + DRF
- **Database:** SQLite
- **ML:** Scikit-Learn + Joblib

</td>
</tr>
</table>

![SmartCommute dashboard screenshot](assets/smartcommute-dashboard-preview.svg)

## Why This Project Stands Out

- Built on the Uber and Lyft Boston ride dataset with 693,071 historical rides.
- Predicts both ride fare and traffic surge conditions from a single request.
- Stores prediction history in SQLite for analytics and auditability.
- Automatically loads the best saved models from `ml/artifacts/`.
- Presents a clean dashboard with live inputs, metrics, trends, and history.

## Business Problem

Ride-share prices change based on distance, hour of day, temperature, pickup and drop-off location, provider, and traffic conditions. SmartCommute helps users compare rides more intelligently by estimating cost and surge risk before they book.

## Dataset And Features

Dataset: Uber & Lyft Boston Ride Dataset

Core features used in the pipeline:

- Distance
- Hour
- Temperature
- Source
- Destination
- Cab Type

Additional engineered inputs support the prediction pipeline, including date-related fields and weather signals used by the surge model.

## Machine Learning Pipeline

The project follows a full ML workflow:

1. Missing value handling.
2. Feature engineering.
3. Categorical encoding.
4. Numerical scaling.
5. Data validation.
6. Model evaluation and model selection.

### Fare Prediction Models

- Linear Regression
- Random Forest Regressor
- Extra Trees Regressor

The best performing model is exported as `price_model.pkl`.

### Surge Prediction Models

- Logistic Regression
- Random Forest Classifier
- Extra Trees Classifier

The best performing model is exported as `traffic_model.pkl`.

## Tech Stack

### Machine Learning

- Python
- Pandas
- NumPy
- Scikit-Learn
- Joblib

### Backend And Data

- Django
- Django REST Framework
- SQLite

### Frontend

- HTML5
- CSS3
- JavaScript
- Chart.js

## API

Predict a ride with:

`POST /api/predict/`

Example request:

```json
{
	"distance": 3.2,
	"hour": 18,
	"temperature": 45,
	"source": "Financial District",
	"destination": "Fenway",
	"cab_type": "Lyft"
}
```

Example response:

```json
{
	"estimated_price": 15.82,
	"traffic_status": "Surge"
}
```

## Product Features

- Real-time fare prediction dashboard.
- Surge and normal traffic indicators.
- Interactive analytics with Chart.js.
- Prediction history stored in the database.
- REST API with input validation and error handling.

## Project Preview

The screenshot below is the current showcase image used on GitHub. If you upload a higher-resolution screenshot later, replace the file in `assets/smartcommute-dashboard-preview.svg` and keep the same reference here.

## Project Structure

```text
SmartCommute/
├── apps/
├── config/
├── ml/
│   └── artifacts/
│       ├── price_model.pkl
│       ├── traffic_model.pkl
│       └── metrics_report.json
├── templates/
├── scripts/
├── tests/
├── data/
├── manage.py
└── requirements.txt
```

## Skills Demonstrated

This project is a strong data science portfolio piece because it demonstrates:

- End-to-end machine learning workflow design.
- Feature engineering for tabular prediction problems.
- Model training, evaluation, and artifact management.
- Backend development with Django and DRF.
- SQL-backed persistence using SQLite.
- REST API design for prediction services.
- Dashboard development and data visualization.
- Production-minded project organization and deployment readiness.

## Local Setup

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python scripts/train_models.py
python manage.py runserver
```

Open the app at:

`http://127.0.0.1:8000`

## Model Outputs

Training writes the core artifacts to `ml/artifacts/`:

- `price_model.pkl`
- `traffic_model.pkl`
- `metrics_report.csv`
- `metrics_report.json`
- `price_feature_importance.csv`
- `traffic_feature_importance.csv`

## Future Improvements

- Live weather integration.
- Google Maps and route-aware pricing.
- Real-time traffic API integration.
- Docker deployment.
- Cloud deployment.
- User authentication.
- Fare comparison across providers.

## Author

Omkar Pednekar

Data Scientist and AI / Machine Learning Engineer portfolio project built with Python, Django, Scikit-Learn, and SQLite.

