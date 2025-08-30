import streamlit as st
import pandas as pd
import plotly.express as px 
from database import init_db, add_expense,get_expenses,delete_expense
from statsmodels.tsa.arima.model import ARIMA
import warnings
warnings.filterwarnings("ignore")
init_db()
st.set_page_config(page_title="Smart Expense Tracker",layout="wide")
st.title("💵 Smart Expense Tracker")
menu=["Add Expense","View Dashboard","Predict Expenses","Delete Expense"]
choice = st.sidebar.selectbox("Menu",menu)
if choice == "Add Expense":
    st.subheader("➕ Add New Expense")
    date = st.date_input("Date")
    category=st.selectbox("Category",["Food","Travel","Rent","Shopping","Other"])
    amount=st.number_input("Amount",min_value=0.0,step=0.01)
    description=st.text_area("Description")
    if st.button("Add Expense"):
        add_expense(str(date),category,amount,description)
        st.success("Expense added successfully!")
elif choice == "View Dashboard":
    st.subheader("📊 Expense Dashboard")
    data= get_expenses()
    df=pd.DataFrame(data,columns=["ID","Date","Category","Amount","Description"])
    if not df.empty:
        st.write("### All Expenses")
        st.dataframe(df[["Date","Category","Amount","Description"]])
        fig = px.pie(df,names="Category",values="Amount",title="Expenses by Category")
        st.plotly_chart(fig)
        df["Date"]=pd.to_datetime(df["Date"])
        fig2=px.line(df,x="Date",y="Amount",title="Spending Over Time",markers=True)
        st.plotly_chart(fig2)
        total=df["Amount"].sum()
        st.info(f"💵 Total Spent:{total}")
    else:
        st.warning("No expenses yet. Add some!")
elif choice == "Predict Expenses":
    st.subheader("🔮 Predict Next Month’s Expenses")
    data = get_expenses()
    df = pd.DataFrame(data, columns=["ID", "Date", "Category", "Amount", "Description"])

    if df.empty:
        st.warning("No data available for prediction. Add some expenses first.")
    else:
        df["Date"] = pd.to_datetime(df["Date"])
        
        # 🔹 Ensure Amount is numeric
        df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce").fillna(0)

        # 🔹 Group by date
        df = df.groupby("Date")["Amount"].sum().reset_index()

        # 🔹 Set Date as index
        df = df.set_index("Date")

        # Fit ARIMA model
        model = ARIMA(df["Amount"], order=(1,1,1))
        model_fit = model.fit()

        # Forecast next 30 days
        forecast = model_fit.forecast(steps=30)

        forecast_df = pd.DataFrame({
            "Date": pd.date_range(df.index[-1] + pd.Timedelta(days=1), periods=30),
            "Predicted Amount": forecast
        })

        st.write("### Next 30 Days Predicted Expenses")
        st.dataframe(forecast_df)

        fig = px.line(forecast_df, x="Date", y="Predicted Amount", title="Predicted Daily Spending")
        st.plotly_chart(fig)

        st.success(f"📅 Predicted Spending for Next Month: {forecast.sum():.2f}")
elif choice == "Delete Expense":
    st.subheader("🗑️ Delete an Expense")
    data = get_expenses()
    df = pd.DataFrame(data, columns=["ID", "Date", "Category", "Amount", "Description"])

    if df.empty:
        st.warning("No expenses available to delete.")
    else:
        st.dataframe(df)

        # Select expense by ID
        expense_id = st.number_input("Enter the ID of the expense to delete:", min_value=1, step=1)

        if st.button("Delete"):
            delete_expense(expense_id)
            st.success(f"Expense with ID {expense_id} has been deleted.")

