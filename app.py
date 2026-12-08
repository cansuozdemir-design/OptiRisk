import streamlit as st
import pandas as pd
import gurobipy as gp
from gurobipy import GRB
from pathlib import Path

st.set_page_config(
    page_title="OptiRisk",
    page_icon="📊",
    layout="wide"
)

st.title("OptiRisk")
st.subheader(
    "Strategic Investment & Resource Optimization"
)

st.write(
    "A data-driven decision support system "
    "for investment portfolio optimization."
)

df = pd.read_csv(
    Path(__file__).parent / "investment_projects.csv"
)

st.sidebar.header("Optimization Parameters")

budget = st.sidebar.slider(
    "Investment Budget ($)",
    100000, 3000000, 1000000, 50000
)

risk_limit = st.sidebar.slider(
    "Maximum Total Risk",
    10, 300, 100
)

employee_limit = st.sidebar.slider(
    "Workforce Capacity",
    20, 500, 200
)

duration_limit = st.sidebar.slider(
    "Maximum Project Duration (Months)",
    3, 24, 18
)

if st.button("Optimize Portfolio", type="primary"):

    try:
        model = gp.Model("OptiRisk")
        model.setParam("OutputFlag", 0)

        n = len(df)

        x = model.addVars(
            n, vtype=GRB.BINARY
        )

        model.setObjective(
            gp.quicksum(
                df["Profit"].iloc[i] * x[i]
                for i in range(n)
            ),
            GRB.MAXIMIZE
        )

        model.addConstr(
            gp.quicksum(
                df["Cost"].iloc[i] * x[i]
                for i in range(n)
            ) <= budget
        )

        model.addConstr(
            gp.quicksum(
                df["Risk"].iloc[i] * x[i]
                for i in range(n)
            ) <= risk_limit
        )

        model.addConstr(
            gp.quicksum(
                df["Employees"].iloc[i] * x[i]
                for i in range(n)
            ) <= employee_limit
        )

        for i in range(n):
            model.addConstr(
                df["Duration"].iloc[i] * x[i]
                <= duration_limit
            )

        model.optimize()

        if model.status == GRB.OPTIMAL:

            selected = [
                i for i in range(n)
                if x[i].X > 0.5
            ]

            portfolio = df.iloc[selected].copy()

            profit = portfolio["Profit"].sum()
            cost = portfolio["Cost"].sum()
            risk = portfolio["Risk"].sum()
            employees = portfolio["Employees"].sum()

            roi = profit / cost * 100 if cost else 0

            st.success("Optimal portfolio identified.")

            c1, c2, c3, c4 = st.columns(4)

                        c1, c2, c3, c4 = st.columns(4)

            c1.metric(
                "Expected Profit",
                f"${profit:,.0f}",
                border=True
            )

            c2.metric(
                "Total Investment",
                f"${cost:,.0f}",
                border=True
            )

            c3.metric(
                "Portfolio ROI",
                f"{roi:.2f}%",
                border=True
            )

            c4.metric(
                "Selected Projects",
                len(portfolio),
                border=True
            )
            st.subheader("Executive Summary")

            st.markdown(
                f"""
                The optimized portfolio recommends
                **{len(portfolio)} investment projects**
                out of {len(df)} available alternatives.

                - **Expected profit:** ${profit:,.2f}
                - **Portfolio ROI:** {roi:.2f}%
                - **Budget utilization:** {cost / budget * 100:.2f}%
                - **Remaining budget:** ${budget - cost:,.2f}
                - **Risk utilization:** {risk / risk_limit * 100:.2f}%
                - **Workforce utilization:** {employees / employee_limit * 100:.2f}%

                The portfolio maximizes expected profit
                under the specified business constraints.
                """
            )

            st.progress(
                float(cost / budget),
                text="Capital Allocation"
            )
            st.subheader("Resource Utilization")

            utilization = pd.DataFrame({
                "Resource": [
                    "Budget", "Risk", "Workforce"
                ],
                "Utilization (%)": [
                    cost / budget * 100,
                    risk / risk_limit * 100,
                    employees / employee_limit * 100
                ]
            })

            st.bar_chart(
                utilization.set_index("Resource")
            )

            st.subheader("Recommended Projects")

            st.dataframe(
                portfolio,
                use_container_width=True
            )

            st.subheader("Profit by Department")

            if not portfolio.empty:
                st.bar_chart(
                    portfolio.groupby(
                        "Department"
                    )["Profit"].sum()
                )

            st.download_button(
                "Download Optimal Portfolio",
                portfolio.to_csv(index=False),
                "optimal_portfolio.csv",
                "text/csv"
            )

        else:
            st.warning("No optimal solution found.")

    except gp.GurobiError:
        st.error(
            "The optimization solver is unavailable. "
            "Please check the Gurobi configuration."
        )

st.divider()

st.caption(
    "Developed by Elif Cansu Özdemir | "
    "Industrial Engineering Portfolio Project"
)

st.caption(
    "This application uses synthetic data "
    "for educational and demonstration purposes."
)
