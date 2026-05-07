# 💸 AI Expense Analyzer

An intelligent and interactive financial analytics dashboard built using Streamlit and Python.

AI Expense Analyzer helps users track expenses, analyze spending behavior, monitor monthly budgets, generate AI-powered financial insights, and evaluate overall financial health using real transaction data.

Designed as a professional-level final year project with practical financial analysis features, structured dashboards, AI integration, and clean UI/UX.

---

# 📸 Application Preview

## 📊 Financial Dashboard

<img width="1240" height="588" alt="Dashboard" src="https://github.com/user-attachments/assets/2755f7b1-9835-4d4e-aca9-59f3ffd5f5c0" />

---

## ✍️ Manual Entry

<img width="1240" height="588" alt="Manual Entry" src="https://github.com/user-attachments/assets/600a630d-ce25-40a3-97cb-1ea5774518b2" />


---

## 📂 CSV Upload

<img width="1240" height="588" alt="CSV Upload" src="https://github.com/user-attachments/assets/a6655783-a46a-4963-8147-213d47779f1f" />


---

## 💰 Budgets

<img width="1240" height="588" alt="Budgets" src="https://github.com/user-attachments/assets/58a46665-3c62-4023-a122-7c26ada83cee" />


---

## 📋 Transactions

<img width="1240" height="588" alt="Transactions" src="https://github.com/user-attachments/assets/a6a10fc9-3367-4779-baea-84dfb761905e" />


---

# 🚀 Features

## 📊 Financial Dashboard

A complete analytics dashboard for visualizing and understanding financial behavior.

Includes:

* Total Income Tracking
* Total Expense Tracking
* Savings Calculation
* Top Spending Category Detection
* Category-wise Expense Breakdown
* Monthly Spending Trend Analysis
* Top Expense Identification
* Financial Health Score

---

## 🤖 AI Financial Insights

Integrated with Groq AI to generate intelligent financial analysis.

The AI system analyzes:

* Spending behavior
* Savings performance
* Expense distribution
* High-risk categories
* Monthly spending trends
* Transaction patterns
* Financial discipline

Outputs:

* Detailed financial observations
* Personalized recommendations
* Expense optimization suggestions
* Spending pattern analysis
* Financial improvement guidance

---

## 🏥 Financial Health Score

A custom financial scoring system that evaluates overall financial stability.

The score is calculated using:

* Savings Rate
* Expense-to-Income Ratio
* Spending Concentration
* Category Dependency
* Expense Behavior
* Budget Discipline

Score Categories:

| Score    | Status    |
| -------- | --------- |
| 85 - 100 | Excellent |
| 70 - 84  | Good      |
| 50 - 69  | Average   |
| 30 - 49  | Poor      |
| 0 - 29   | Critical  |

---

## 💰 Monthly Budget Tracking

Users can:

* Set monthly budgets
* Update budgets
* Delete budgets
* Track budget utilization
* Monitor remaining budget
* View usage percentage
* Receive budget alerts

Budget system supports:

* Category-wise monthly limits
* Current month expense tracking
* Overspending detection
* Budget warning notifications

---

## 🚨 Smart Budget Alerts

Automatic alert generation for:

* Budget exceeded
* Budget nearing limit
* High-risk spending behavior

Examples:

* Budget exceeded warnings
* 80% utilization alerts
* Monthly overspending notifications

---

## 📋 Transaction Management

Complete transaction management system.

Features:

* Add transactions manually
* Upload CSV transaction files
* Edit existing transactions
* Delete transactions
* Reset all transactions
* Download transactions as CSV
* Auto-categorization support

Supported transaction types:

* Income
* Expense

Supported categories:

* Food
* Travel
* Shopping
* Bills
* Entertainment
* Health
* Salary
* Other

---

## 📂 CSV Upload Support

Users can upload financial data using CSV files.

Supported format:

| Date       | Amount | Category | Description | Type    |
| ---------- | ------ | -------- | ----------- | ------- |
| 2026-05-01 | 1500   | Food     | Restaurant  | Expense |

---

## 📈 Interactive Data Visualization

Charts included:

* Category Breakdown Pie Chart
* Monthly Spending Trend Chart
* Top Expenses Visualization

Built using Plotly for interactive analytics.

---

## 📥 PDF Report Generation

Generate downloadable financial reports containing:

* Financial summaries
* Charts
* Insights
* Budget analysis
* Expense breakdowns

---

# 🧠 AI Insight System

The AI analysis engine uses:

* Groq API
* Llama 3.3 70B Model

The system processes:

* Financial totals
* Savings behavior
* Category distribution
* Largest expenses
* Monthly trends
* Transaction volume
* Spending concentration

This enables significantly more detailed and intelligent financial analysis compared to traditional rule-based systems.

---

# 🛠️ Tech Stack

## Frontend

* Streamlit

## Backend

* Python

## Data Processing

* Pandas

## Data Visualization

* Plotly

## AI Integration

* Groq API
* Llama 3.3 70B Versatile

## Environment Management

* python-dotenv

## Report Generation

* FPDF

---

# 📁 Project Structure

```text
Personal-Expense-Tracker/
│
├── data/
│   ├── budgets.json
│   └── user_data.csv
│
├── modules/
│   ├── ai_insights.py
│   ├── analyzer.py
│   ├── budget.py
│   ├── categorizer.py
│   ├── data_handler.py
│   ├── insights.py
│   └── report_generator.py
│
├── ui/
│   ├── budget_ui.py
│   ├── charts.py
│   ├── dashboard.py
│   ├── filters.py
│   ├── input_form.py
│   └── transactions.py
│
├── app.py
├── requirements.txt
└── .env.example
```

---

# ⚙️ Installation Guide

## 1️⃣ Clone Repository

```bash
git clone https://github.com/SathyaVasagan/Personal-Expense-Tracker.git
```

---

## 2️⃣ Move into Project Folder

```bash
cd Personal-Expense-Tracker
```

---

## 3️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
```

---

## 4️⃣ Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

---

## 5️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 6️⃣ Configure Environment Variables

Create a `.env` file in the project root.

Add:

```env
GROQ_API_KEY=your_groq_api_key_here
```

---

## 7️⃣ Run Application

```bash
streamlit run app.py
```

**or**

```bash
python -m streamlit run app.py
```

---

# 📌 How Budget Tracking Works

The budget system tracks:

* Monthly expense usage
* Category-wise spending
* Remaining budget balance
* Overspending behavior

Important:

* Budgets apply only to expenses
* Salary/Income is excluded from budget tracking
* Budget calculations reset monthly
* Alerts trigger automatically when limits are crossed

---

# 📌 How Financial Health Score Works

The financial health engine evaluates:

## Savings Analysis

Checks:

* Savings percentage
* Expense efficiency
* Financial discipline

---

## Expense Analysis

Detects:

* Overspending
* Expense imbalance
* High-risk categories

---

## Spending Distribution

Analyzes:

* Category dependency
* Spending concentration
* Financial stability

---

## Trend Analysis

Compares:

* Month-over-month spending
* Expense growth patterns
* Spending improvements

---

# 📌 Supported Filters

Dashboard filtering supports:

* Overall Financial View
* Month-wise Analysis

Selecting a month dynamically updates:

* KPIs
* Charts
* Insights
* AI Analysis
* Transactions
* Expense breakdowns

---

# 🎯 Key Highlights

✅ AI-Powered Financial Analysis
✅ Professional Dashboard UI
✅ Real-Time Expense Tracking
✅ Interactive Data Visualization
✅ Financial Health Scoring
✅ Budget Management System
✅ PDF Report Generation
✅ CSV Upload & Export
✅ Smart Financial Insights
✅ Modular Architecture

---

# 📚 Learning Outcomes

This project demonstrates practical implementation of:

* Data Analytics
* Financial Analysis
* AI Integration
* Dashboard Development
* Streamlit Application Development
* Data Visualization
* State Management
* File Handling
* Modular Python Architecture
* UI/UX Design Principles

---

# 🔒 Environment Variables

Required environment variables:

```env
GROQ_API_KEY=your_groq_api_key_here
```

---

# 📦 Requirements

Main libraries used:

```text
streamlit
pandas
plotly
python-dotenv
groq
fpdf
matplotlib
```

---

# 🚀 Future Improvements

Potential future enhancements:

* User Authentication
* Cloud Database Integration
* Multi-user Support
* Real-time Notifications
* Predictive Expense Forecasting
* OCR Bill Scanning
* Mobile Responsive Optimization
* Export to Excel
* Recurring Expense Tracking
* Investment Analysis

---

# 👨‍💻 Developed By

**Sathya Vasagan E**

Computer Science & Business Systems

---

# 🌐 Connect With Me

<div align="center">

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Sathya%20Vasagan-0A66C2?style=for-the-badge\&logo=linkedin\&logoColor=white)](https://www.linkedin.com/in/sathya-vasagan/)

</div>

---

# ⭐ Project Goal

The goal of this project is to provide users with an intelligent and practical financial analytics platform that goes beyond simple expense tracking by integrating:

* AI-driven financial analysis
* Financial health evaluation
* Budget monitoring
* Behavioral spending analysis
* Interactive financial visualization

---

# 📄 License

This project is developed for educational and portfolio purposes.
