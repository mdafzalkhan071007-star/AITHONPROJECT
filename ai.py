import spacy # type: ignore
import pandas as pd
from sklearn.linear_model import LinearRegression # type: ignore
from sklearn.model_selection import train_test_split # type: ignore
from datetime import datetime, timedelta
import numpy as np

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

# Simple keyword-based categorization
categories = {
    'Food': ['food', 'restaurant', 'grocery', 'meal', 'eat', 'drink', 'coffee'],
    'Transport': ['bus', 'train', 'taxi', 'uber', 'fuel', 'parking', 'travel'],
    'Entertainment': ['movie', 'game', 'party', 'concert', 'book', 'music'],
    'Education': ['book', 'course', 'tuition', 'school', 'study'],
    'Utilities': ['electricity', 'water', 'internet', 'phone', 'bill'],
    'Health': ['doctor', 'medicine', 'pharmacy', 'gym'],
    'Shopping': ['clothes', 'shopping', 'buy', 'store'],
    'Other': []
}

def categorize_expense(description):
    doc = nlp(description.lower())
    for category, keywords in categories.items():
        if any(keyword in description.lower() for keyword in keywords):
            return category
    return 'Other'

def predict_spending(expenses):
    # expenses is list of Expense objects
    if len(expenses) < 2:
        return 0  # Not enough data

    # Group by month
    df = pd.DataFrame([{'date': e.date, 'amount': e.amount} for e in expenses])
    df['month'] = df['date'].dt.to_period('M')
    monthly_spending = df.groupby('month')['amount'].sum().reset_index()
    monthly_spending['month_num'] = (monthly_spending['month'] - monthly_spending['month'].min()).apply(lambda x: x.n)

    if len(monthly_spending) < 2:
        return monthly_spending['amount'].iloc[-1] if not monthly_spending.empty else 0

    X = monthly_spending[['month_num']]
    y = monthly_spending['amount']

    model = LinearRegression()
    model.fit(X, y)

    next_month = monthly_spending['month_num'].max() + 1
    prediction = model.predict([[next_month]])[0]
    return max(0, prediction)  # Ensure non-negative

def optimize_budget(current_budget, predicted_spending, goals):
    # Simple optimization: adjust budget based on prediction
    total_predicted = sum(predicted_spending.values())
    total_budget = sum(b.amount for b in current_budget)
    if total_predicted > total_budget:
        # Suggest increasing budget or cutting categories
        suggestions = []
        for b in current_budget:
            if b.category in predicted_spending and predicted_spending[b.category] > b.amount:
                suggestions.append(f"Increase {b.category} budget by {predicted_spending[b.category] - b.amount}")
        return suggestions
    return ["Budgets are sufficient."]
