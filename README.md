# OptiRisk


### Strategic Investment & Resource Optimization System

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas)
![Gurobi](https://img.shields.io/badge/Optimization-Gurobi-red)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
## Live Demo

[Launch OptiRisk Application](https://optirisk-cansu.streamlit.app/)

Explore the interactive investment optimization dashboard and customize business constraints in real time. 
## Project Overview

OptiRisk is a data-driven decision support system designed to optimize investment portfolios under financial and operational constraints.

The project combines business analytics, financial analysis, risk assessment, and mathematical optimization to support strategic decision-making.

## Business Problem

Organizations frequently face limited budgets, workforce capacity, and risk tolerance when selecting investment projects.

OptiRisk addresses this challenge by identifying the portfolio that maximizes expected profit while satisfying predefined business constraints.

## Key Features

- Exploratory Data Analysis (EDA)
- Financial Performance and ROI Analysis
- Investment Risk Classification
- Binary Integer Programming
- Budget Scenario Analysis
- Risk Sensitivity Analysis
- Workforce Capacity Optimization
- Project Duration Constraints
- Model Validation and Testing
- Interactive Streamlit Dashboard
- CSV Export of Recommended Portfolios

## Dataset

The project uses a synthetic dataset of 100 investment projects across five business departments:

- Finance
- Technology
- Operations
- Research & Development
- Supply Chain

Each project includes investment cost, expected profit, risk score, duration, workforce requirements, and return on investment.

## Mathematical Optimization Model

The optimization model uses Binary Integer Programming to maximize total expected profit.

### Objective

Maximize the total expected profit of selected investment projects.

### Constraints

- Maximum investment budget
- Maximum aggregate risk score
- Available workforce capacity
- Maximum individual project duration

### Decision Variables

Each project is represented by a binary decision variable:

- 1: Project selected
- 0: Project not selected

The model is implemented using the Gurobi optimization solver.

## Interactive Dashboard

The Streamlit dashboard allows users to adjust:

- Investment budget
- Risk tolerance
- Workforce capacity
- Maximum project duration

The application calculates the recommended investment portfolio and displays financial performance indicators, resource utilization, and department-level results.

## Model Validation

The notebook includes tests for:

- Optimal solution status
- Budget feasibility
- Risk constraint satisfaction
- Workforce feasibility
- Duration constraint satisfaction
- Objective function consistency
- Independent enumeration of the baseline model

## Technologies Used

| Technology | Application |
|---|---|
| Python | Programming |
| Pandas | Data analysis |
| NumPy | Numerical computing |
| Matplotlib | Data visualization |
| Gurobi | Mathematical optimization |
| Streamlit | Interactive dashboard |
| Google Colab | Development environment |
| GitHub | Version control and documentation |

## Repository Structure

- `OptiRisk.ipynb` — Analysis, optimization, and validation
- `investment_projects.csv` — Synthetic investment dataset
- `app.py` — Interactive Streamlit application
- `requirements.txt` — Application dependencies
- `README.md` — Project documentation
- `LICENSE` — MIT License

## Running the Application

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Launch the dashboard:

```bash
streamlit run app.py
```

A compatible Gurobi license is required. The small demonstration model is designed to fit within the size limits of Gurobi's restricted license.

## Business Applications

- Management Consulting
- Investment Portfolio Planning
- Risk Advisory
- Strategic Resource Allocation
- Operations Research
- Business Intelligence
- Financial Decision Support

## Limitations and Future Improvements

The dataset is synthetic and intended for educational and demonstration purposes.

Risk scores are simplified additive indicators rather than validated financial risk measures. Expected profits are deterministic estimates, and workforce requirements are assumed to be additive.

Potential future improvements include stochastic optimization, project scheduling, uncertainty modeling, and real-world data integration.

## Author

**Elif Cansu Özdemir**

Industrial Engineering Student | Özyeğin University

Interests: Business Analytics, Operations Research, Management Consulting, and Technology.

## License

This project is distributed under the MIT License.
