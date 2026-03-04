import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
from recommender import recommend_resources
from sklearn.preprocessing import LabelEncoder

st.set_page_config(
    page_title="Smart Railway Planner",
    page_icon="🚆",
    layout="wide"
)

# ---------- Custom CSS ----------

st.markdown("""
<style>

.main {
background-color: #0E1117;
}

.metric-card {
background-color:#1f2937;
padding:20px;
border-radius:10px;
text-align:center;
color:white;
}

.sidebar .sidebar-content {
background-color:#111827;
}

</style>
""", unsafe_allow_html=True)

# ---------- Title ----------

st.title("🚆 Smart Railway Resource Planning Dashboard")

st.write("AI-powered decision support system for railway planners")

# ---------- Load Data ----------

df = pd.read_csv("railway_data.csv")
model = joblib.load("demand_model.pkl")

# ---------- Sidebar ----------

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go To",
    [
        "Dashboard",
        "Demand Analysis",
        "Peak Hours",
        "Overcrowding Monitor",
        "Demand Prediction"
    ]
)

# ---------- DASHBOARD ----------

if page == "Dashboard":

    st.header("System Overview")

    col1,col2,col3,col4 = st.columns(4)

    total_trains = len(df)
    avg_passengers = int(df["Passenger_Count"].mean())
    avg_delay = int(df["Delay_Minutes"].mean())
    overcrowded = len(df[df["Passenger_Count"]>df["Seat_Capacity"]])

    col1.metric("Total Trains",total_trains)
    col2.metric("Avg Passengers",avg_passengers)
    col3.metric("Avg Delay",avg_delay)
    col4.metric("Overcrowded Trains",overcrowded)

    st.subheader("Passenger Demand by Route")

    route_demand = df.groupby("Route")["Passenger_Count"].mean().reset_index()

    fig = px.bar(
        route_demand,
        x="Passenger_Count",
        y="Route",
        orientation="h",
        color="Passenger_Count",
        color_continuous_scale="viridis"
    )

    st.plotly_chart(fig,use_container_width=True)

# ---------- DEMAND ANALYSIS ----------

elif page == "Demand Analysis":

    st.header("Passenger Demand Analysis")

    hourly = df.groupby("Hour")["Passenger_Count"].mean().reset_index()

    fig = px.line(
        hourly,
        x="Hour",
        y="Passenger_Count",
        markers=True,
        title="Average Passenger Demand by Hour"
    )

    st.plotly_chart(fig,use_container_width=True)

    st.subheader("Demand Distribution")

    fig2 = px.histogram(
        df,
        x="Passenger_Count",
        nbins=40,
        color_discrete_sequence=["#6366f1"]
    )

    st.plotly_chart(fig2,use_container_width=True)

# ---------- PEAK HOURS ----------

elif page == "Peak Hours":

    st.header("Peak Travel Hour Detection")

    peak = df.groupby("Hour")["Passenger_Count"].mean().reset_index()

    fig = px.bar(
        peak,
        x="Hour",
        y="Passenger_Count",
        color="Passenger_Count",
        color_continuous_scale="reds"
    )

    st.plotly_chart(fig,use_container_width=True)

    top = peak.sort_values("Passenger_Count",ascending=False).head(5)

    st.subheader("Top 5 Peak Hours")

    st.table(top)

# ---------- OVERCROWDING ----------

elif page == "Overcrowding Monitor":

    st.header("Overcrowded Trains Monitor")

    df["Occupancy"] = df["Passenger_Count"]/df["Seat_Capacity"]

    overcrowded = df[df["Occupancy"]>1]

    st.dataframe(overcrowded)

    fig = px.scatter(
        df,
        x="Seat_Capacity",
        y="Passenger_Count",
        color="Occupancy",
        title="Capacity vs Passenger Load"
    )

    st.plotly_chart(fig,use_container_width=True)

# ---------- DEMAND PREDICTION ----------

elif page == "Demand Prediction":

    st.header("AI Demand Forecast")

    col1,col2 = st.columns(2)

    source = col1.selectbox("Source",df["Source"].unique())
    destination = col2.selectbox("Destination",df["Destination"].unique())

    hour = st.slider("Departure Hour",0,23)

    weekend = st.selectbox("Weekend",[0,1])
    holiday = st.selectbox("Holiday",[0,1])

    delay = st.slider("Expected Delay",0,60)

    le1 = LabelEncoder()
    le2 = LabelEncoder()

    df["Source"] = le1.fit_transform(df["Source"])
    df["Destination"] = le2.fit_transform(df["Destination"])

    src = le1.transform([source])[0]
    dst = le2.transform([destination])[0]

    prediction = model.predict([[src,dst,hour,weekend,holiday,delay]])

    predicted = int(prediction[0])

    st.subheader("Predicted Passenger Demand")

    st.metric("Passengers",predicted)

    capacity = 600

    recommendation = recommend_resources(predicted,capacity)

    st.subheader("AI Recommendation")

    st.success(recommendation)