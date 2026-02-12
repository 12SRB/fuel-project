# Fuel Route Backend Assignment 🚗⛽

Backend Django Engineer Coding Assessment  
Developed by: Ruturaj Bhosale  
Repository: https://github.com/12SRB/fuel-project

---

## 📌 Project Overview

This project is a backend API service built using **Django** and **Django REST Framework**.

It calculates:

- Route distance between two cities
- Fuel required based on vehicle mileage
- Fuel stops required (max range 500 miles)
- Simulated fuel pricing per segment
- Total fuel cost
- Cheapest fuel stop suggestion
- Route geometry for map visualization

The API uses **OpenRouteService** (free routing API) for real route calculation.

---

## 🏗 Architecture & Design Approach

The project follows clean backend architecture principles:

- Modular Django App Structure
- Environment Variable based API key handling
- Single-responsibility function design
- Proper error handling for API failures
- Optimized API calls (only required external calls)

---

## ⚙️ Tech Stack

- Python 3.10+
- Django 5+
- Django REST Framework
- OpenRouteService API
- Postman (for API testing)

---

## 📂 Project Structure

```
fuel-project/
│
├── fuelapi/                # Django project configuration
│
├── routeapp/               # Core business logic
│   ├── views.py            # Route + fuel calculation logic
│   ├── urls.py             # API routing
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🔐 Environment Setup

Create a `.env` file in project root:

```
OPENROUTESERVICE_API_KEY=your_api_key_here
```

Make sure `.env` is added to `.gitignore`.

---

## 🚀 Installation & Setup

Clone repository:

```
git clone https://github.com/12SRB/fuel-project.git
cd fuel-project
```

Create virtual environment:

```
python -m venv venv
```

Activate environment:

Windows:
```
venv\Scripts\activate
```

Install dependencies:

```
pip install -r requirements.txt
```

Run server:

```
python manage.py runserver
```

---

## 🔎 API Endpoint

### GET Route API

```
http://127.0.0.1:8000/api/route/?start=New%20York&end=Chicago
```

---

## 📊 Sample Response

```json
{
  "start": "New York",
  "end": "Chicago",
  "total_distance_miles": 796.89,
  "vehicle_range_miles": 500,
  "vehicle_mileage_mpg": 10,
  "total_fuel_cost_usd": 306.83,
  "fuel_stations": [...],
  "cheapest_station": {...},
  "route_geometry": "encoded_polyline"
}
```

# Environment Variable Required:

Set your OpenRouteService API key before running the project:

Windows:
setx ORS_API_KEY your_api_key

Mac/Linux:
export ORS_API_KEY=your_api_key

## 🚘 Business Logic Assumptions

- Vehicle maximum range: 500 miles
- Mileage: 10 miles per gallon
- Fuel price simulated between $3.2 – $4.5 per gallon
- Fuel stops calculated dynamically
- Cheapest fuel segment determined via price comparison

---

## 🧠 Optimization Strategy

- Only 2 external API calls:
  - Geocoding API
  - Directions API
- No unnecessary repeated requests
- Proper API failure handling
- Graceful fallback responses

---

## 🧪 Postman Testing

A Postman Collection is included for easy testing.

Steps:
1. Import collection
2. Set start and end query parameters
3. Execute request
4. Verify JSON response

---

## 🎥 Loom Video

A Loom walkthrough video demonstrates:

- Project structure
- Code explanation
- API testing
- Business logic walkthrough

(Video link submitted in assessment)

## ✅ Status

Assignment Completed Successfully  
All requirements implemented as per document.

