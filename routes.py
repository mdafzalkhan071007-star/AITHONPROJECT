from app import app
from db import db
from models import Expense, Budget, Goal, Alert, User
from ai import categorize_expense, predict_spending, optimize_budget
from flask import request, jsonify # type: ignore
from datetime import datetime

# Assume user_id = 1 for simplicity
user_id = 1

@app.route('/api/expenses', methods=['GET', 'POST'])
def expenses():
    if request.method == 'POST':
        data = request.json
        description = data['description']
        amount = data['amount']
        category = categorize_expense(description)
        expense = Expense(description=description, amount=amount, category=category, user_id=user_id)
        db.session.add(expense)
        db.session.commit()

        # Check for alerts
        budgets = Budget.query.filter_by(user_id=user_id).all()
        for b in budgets:
            if b.category == category:
                expenses_in_category = Expense.query.filter_by(user_id=user_id, category=category).all()
                total = sum(e.amount for e in expenses_in_category)
                if total > b.amount:
                    alert = Alert(message=f"Budget exceeded for {category}: {total} > {b.amount}", type='threshold', user_id=user_id)
                    db.session.add(alert)
        db.session.commit()

        return jsonify({'message': 'Expense added', 'category': category}), 201
    else:
        expenses = Expense.query.filter_by(user_id=user_id).all()
        return jsonify([{'id': e.id, 'description': e.description, 'amount': e.amount, 'date': e.date.isoformat(), 'category': e.category} for e in expenses])

@app.route('/api/budgets', methods=['GET', 'POST'])
def budgets():
    if request.method == 'POST':
        data = request.json
        budget = Budget(category=data['category'], amount=data['amount'], user_id=user_id)
        db.session.add(budget)
        db.session.commit()
        return jsonify({'message': 'Budget set'}), 201
    else:
        budgets = Budget.query.filter_by(user_id=user_id).all()
        return jsonify([{'id': b.id, 'category': b.category, 'amount': b.amount} for b in budgets])

@app.route('/api/goals', methods=['GET', 'POST'])
def goals():
    if request.method == 'POST':
        data = request.json
        goal = Goal(name=data['name'], target_amount=data['target'], deadline=datetime.fromisoformat(data['deadline']), user_id=user_id)
        db.session.add(goal)
        db.session.commit()
        return jsonify({'message': 'Goal set'}), 201
    else:
        goals = Goal.query.filter_by(user_id=user_id).all()
        return jsonify([{'id': g.id, 'name': g.name, 'target': g.target_amount, 'current': g.current_amount, 'deadline': g.deadline.isoformat() if g.deadline else None} for g in goals])

@app.route('/api/alerts', methods=['GET'])
def alerts():
    alerts = Alert.query.filter_by(user_id=user_id).all()
    return jsonify([{'id': a.id, 'message': a.message, 'type': a.type, 'date': a.date.isoformat()} for a in alerts])

@app.route('/api/predict', methods=['GET'])
def predict():
    expenses = Expense.query.filter_by(user_id=user_id).all()
    prediction = predict_spending(expenses)
    return jsonify({'predicted_next_month': prediction})

@app.route('/api/optimize', methods=['GET'])
def optimize():
    budgets = Budget.query.filter_by(user_id=user_id).all()
    expenses = Expense.query.filter_by(user_id=user_id).all()
    # Group expenses by category for prediction
    from collections import defaultdict
    cat_expenses = defaultdict(list)
    for e in expenses:
        cat_expenses[e.category].append(e)
    predicted = {cat: predict_spending(exps) for cat, exps in cat_expenses.items()}
    suggestions = optimize_budget(budgets, predicted, [])
    return jsonify({'suggestions': suggestions})
