# 🌾 CropSense — AI Crop Recommendation App

> An attractive, full-stack web application that uses **IBM Watson Machine Learning** to recommend the best crop for your land based on soil nutrient levels and climate conditions.

---

## Table of Contents

1. [Overview](#overview)
2. [Features](#features)
3. [Tech Stack](#tech-stack)
4. [Project Structure](#project-structure)
5. [Quick Start](#quick-start)
6. [Input Parameters](#input-parameters)
7. [Supported Crops](#supported-crops)
8. [API Reference](#api-reference)
9. [IBM Watson ML Configuration](#ibm-watson-ml-configuration)
10. [Sample Test Values](#sample-test-values)
11. [Deployment](#deployment)
12. [Troubleshooting](#troubleshooting)

---

## Overview

CropSense is a web-based crop advisory tool that takes **7 soil and climate parameters** as input and returns a smart recommendation of the most suitable crop to grow. The prediction is powered by a machine learning model deployed on **IBM Watson Machine Learning (au-syd region)**.

The application consists of:
- A **Python Flask** backend that securely fetches an IBM IAM token and forwards requests to the Watson ML deployment.
- A **responsive HTML/CSS/JS** frontend with a clean green agricultural theme, animated result cards, and inline form validation.

---

## Features

- **AI-Powered Predictions** — Real-time inference from an IBM Watson ML deployment
- **7 Soil & Climate Inputs** — N, P, K, Temperature, Humidity, pH, Rainfall
- **Attractive UI** — Responsive card layout with green agricultural theme
- **Result Card** — Displays recommended crop with emoji, description, and a summary of entered parameters
- **Input Validation** — Inline red-highlight error feedback before any API call is made
- **Loading State** — Animated spinner with "Analysing…" text during inference
- **22 Crop Classes** — Covers grains, legumes, fruits, and cash crops
- **Sample Data Button** — Prefills form with known good test values

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.8+, Flask 3.x |
| ML Platform | IBM Watson Machine Learning (au-syd) |
| Authentication | IBM IAM token (API key → Bearer token) |
| Frontend | Vanilla HTML5, CSS3, JavaScript (ES2020) |
| HTTP Client | Python `requests` library |
| Server (prod) | Gunicorn |

---

## Project Structure

```
Crop-BOB/
├── app.py                 # Flask backend — IAM auth + Watson ML proxy
├── requirements.txt       # Python dependencies
├── README.md              # This file
└── templates/
    └── index.html         # Single-page frontend (form + result card)
```

---

## Quick Start

### Prerequisites

- Python 3.8 or higher
- `pip` package manager
- Internet access (to reach IBM Cloud IAM and Watson ML endpoints)

### 1. Clone / open the project

```bash
cd Crop-BOB
```

### 2. (Recommended) Create a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the development server

```bash
python app.py
```

You should see:

```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### 5. Open in your browser

```
http://localhost:5000
```

---

## Input Parameters

All 7 fields are required. The model was trained on the **Crop Recommendation Dataset**.

| Field | Full Name | Unit | Typical Range |
|-------|-----------|------|---------------|
| `N` | Nitrogen content in soil | kg/ha | 0 – 140 |
| `P` | Phosphorus content in soil | kg/ha | 5 – 145 |
| `K` | Potassium content in soil | kg/ha | 5 – 205 |
| `temperature` | Average ambient temperature | °C | 8 – 44 |
| `humidity` | Relative humidity | % | 14 – 100 |
| `ph` | Soil pH value | 0 – 14 | 3.5 – 9.9 |
| `rainfall` | Annual rainfall | mm | 20 – 300 |

---

## Supported Crops

The model can predict **22 crop classes**:

| # | Crop | Category |
|---|------|----------|
| 1 | Rice | Cereal |
| 2 | Maize | Cereal |
| 3 | Chickpea | Legume |
| 4 | Kidney Beans | Legume |
| 5 | Pigeon Peas | Legume |
| 6 | Moth Beans | Legume |
| 7 | Mung Bean | Legume |
| 8 | Black Gram | Legume |
| 9 | Lentil | Legume |
| 10 | Pomegranate | Fruit |
| 11 | Banana | Fruit |
| 12 | Mango | Fruit |
| 13 | Grapes | Fruit |
| 14 | Watermelon | Fruit |
| 15 | Muskmelon | Fruit |
| 16 | Apple | Fruit |
| 17 | Orange | Fruit |
| 18 | Papaya | Fruit |
| 19 | Coconut | Fruit |
| 20 | Cotton | Cash Crop |
| 21 | Jute | Cash Crop |
| 22 | Coffee | Cash Crop |

---

## API Reference

### `GET /`

Returns the main HTML page.

---

### `POST /predict`

Calls the IBM Watson ML deployment and returns a crop recommendation.

**Request**

```http
POST /predict
Content-Type: application/json
```

```json
{
  "N": 90,
  "P": 42,
  "K": 43,
  "temperature": 20.9,
  "humidity": 82.0,
  "ph": 6.5,
  "rainfall": 202.9
}
```

**Success Response — `200 OK`**

```json
{
  "crop": "rice",
  "emoji": "🌾",
  "info": "Thrives in humid, waterlogged conditions. Staple food for over half the world."
}
```

**Error Response — `400 Bad Request`**

```json
{
  "error": "Missing field: humidity"
}
```

**Error Response — `502 Bad Gateway`**

```json
{
  "error": "IBM Watson ML error: <upstream response text>"
}
```

---

## IBM Watson ML Configuration

| Setting | Value |
|---------|-------|
| **API Key** | `jsyEMu5X3jstv1SHMKL3DHs_jLtXt1T3IsFUFInfUNEw` |
| **Deployment ID** | `019f213e-2514-772c-bfac-339f83a54a09` |
| **Public Endpoint** | `https://au-syd.ml.cloud.ibm.com/ml/v4/deployments/019f213e-2514-772c-bfac-339f83a54a09/predictions?version=2021-05-01` |
| **IAM Token URL** | `https://iam.cloud.ibm.com/identity/token` |
| **Region** | `au-syd` (Sydney, Australia) |
| **API Version** | `2021-05-01` |

The Flask backend automatically exchanges the API key for a short-lived IAM Bearer token on every `/predict` request.

---

## Sample Test Values

Use these to verify the app is working correctly end-to-end.

| Crop | N | P | K | Temp (°C) | Humidity (%) | pH | Rainfall (mm) |
|------|---|---|---|-----------|-------------|-----|--------------|
| **Rice** | 90 | 42 | 43 | 20.9 | 82.0 | 6.5 | 202.9 |
| **Maize** | 20 | 27 | 30 | 24.6 | 60.0 | 7.0 | 103.0 |
| **Chickpea** | 40 | 67 | 19 | 18.9 | 16.9 | 7.2 | 89.9 |
| **Banana** | 107 | 28 | 29 | 25.6 | 80.3 | 7.1 | 226.6 |
| **Grapes** | 23 | 132 | 200 | 23.7 | 81.7 | 6.0 | 69.7 |
| **Coffee** | 101 | 28 | 30 | 25.5 | 58.9 | 6.5 | 158.8 |
| **Cotton** | 118 | 48 | 20 | 24.0 | 79.8 | 6.5 | 81.2 |
| **Watermelon** | 99 | 17 | 50 | 24.9 | 85.2 | 6.5 | 50.8 |

---

## Deployment

### Development (Flask built-in server)

```bash
python app.py
```

### Production (Gunicorn)

```bash
gunicorn --workers 4 --bind 0.0.0.0:8000 app:app
```

### Docker (optional)

Create a `Dockerfile`:

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["gunicorn", "--workers", "2", "--bind", "0.0.0.0:5000", "app:app"]
```

Build and run:

```bash
docker build -t cropsense .
docker run -p 5000:5000 cropsense
```

---

## Troubleshooting

| Problem | Likely Cause | Fix |
|---------|-------------|-----|
| `401 Unauthorized` from IBM | API key expired or invalid | Regenerate the API key in IBM Cloud |
| `502 Bad Gateway` | Watson ML endpoint unreachable | Check your internet / VPN; verify the deployment is active in IBM Cloud |
| `Connection refused` on port 5000 | Flask not running | Run `python app.py` first |
| All fields show red error | Form submitted empty | Fill in all 7 numeric fields before clicking Recommend |
| `ModuleNotFoundError: flask` | Dependencies not installed | Run `pip install -r requirements.txt` |
| Slow first response (~3–5 s) | IAM token fetch + cold ML start | Normal on first call; subsequent calls are faster |

---

## License

This project is for educational and demonstration purposes.
