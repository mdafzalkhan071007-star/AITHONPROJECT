# Intelligent Personal Finance Manager for Students

This is an AI-enhanced financial management web application designed for student budgeting and expense tracking.

## Features

- Automated expense categorization using NLP (spaCy)
- Predictive spending analysis using machine learning (scikit-learn)
- Budget setting and monitoring
- Financial goal setting and progress tracking
- Alert system for budget thresholds

## Setup

1. Create a virtual environment: `python -m venv venv`
2. Activate it: `venv\Scripts\activate` (Windows)
3. Install dependencies: `pip install -r requirements.txt`
4. Download spaCy model: `python -m spacy download en_core_web_sm`
5. Run the app: `python backend/app.py`

## Usage

- Visit [http://localhost:5000](http://localhost:5000) for the home page
- Go to /dashboard to view expenses, budgets, goals, alerts, and predictions
- Add expenses at /add_expense
- Use API endpoints for programmatic access

## API Endpoints

- GET/POST /api/expenses: Manage expenses (auto-categorizes on POST)
- GET/POST /api/budgets: Set and get budgets
- GET/POST /api/goals: Set and get financial goals
- GET /api/alerts: Get alerts (generated when budgets exceeded)
- GET /api/predict: Get predicted spending for next month
- GET /api/optimize: Get budget optimization suggestions

## Project Structure

- backend/: Flask app, models, routes, AI logic
- frontend/: Templates, static files (CSS, JS)
- requirements.txt: Dependencies
- README.md: This file
