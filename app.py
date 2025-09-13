from flask import Flask, request, jsonify, render_template # type: ignore
from datetime import datetime
import os

app = Flask(__name__, template_folder='../frontend/templates', static_folder='../frontend/static')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///finance.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

from db import db
db.init_app(app)

# Import models and routes after db is defined
from models import User, Expense, Budget, Goal, Alert
from routes import *
from ai import categorize_expense, predict_spending

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    # Get user data, expenses, etc.
    expenses = Expense.query.all()
    budgets = Budget.query.all()
    goals = Goal.query.all()
    alerts = Alert.query.all()
    return render_template('dashboard.html', expenses=expenses, budgets=budgets, goals=goals, alerts=alerts)

@app.route('/add_expense')
def add_expense():
    return render_template('add_expense.html')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
