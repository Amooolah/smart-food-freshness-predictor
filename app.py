from datetime import datetime
import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
from pathlib import Path

# ==============================
# Page Configuration
# ==============================

st.set_page_config(
    page_title="Fresh Nature | Food Predictor",
    page_icon="🌿",
    layout="wide"
)

# ==============================
# Nature Theme CSS
# ==============================

st.markdown("""
<style>

.stApp {
    background-color: #F5F7EF;
    color: #263D2C;
}

html, body, [class*="css"] {
    color: #263D2C !important;
}

p, label, span, li, div {
    color: #263D2C;
}

h1, h2, h3, h4 {
    color: #315B42 !important;
}

.hero {
    background: linear-gradient(120deg, #315B42, #668B60);
    padding: 35px;
    border-radius: 22px;
    color: white !important;
    margin-bottom: 25px;
}

.hero h1, .hero p {
    color: white !important;
}

.section-title {
    color: #183D28 !important;
    font-size: 23px;
    font-weight: bold;
    margin-top: 20px;
}

/* Prediction Results text */
[data-testid="stMetricLabel"],
[data-testid="stMetricValue"],
[data-testid="stMarkdownContainer"] p {
    color: Black !important;
    font-weight: 600;
}

/* Result messages */
[data-testid="stAlert"] p {
    color: Black !important;
    font-weight: bold;
}

/* Chart text */
.js-plotly-plot .plotly text {
    fill: #183D28 !important;
}

.stSelectbox label,
.stNumberInput label {
    color: #315B42 !important;
    font-weight: 600;
}

input {
    color: #263D2C !important;
    background-color: white !important;
}

.stButton > button {
    background-color: #416B4A;
    color: white !important;
    border-radius: 12px;
    border: none;
    padding: 12px 25px;
    font-weight: bold;
    width: 100%;
}

.stButton > button p {
    color: white !important;
}

[data-testid="stMetricValue"],
[data-testid="stMetricLabel"] {
    color: #315B42 !important;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==============================
# Load Model
# ==============================

MODEL_PATH = (
    Path(__file__).parent
    / "models"
    / "freshness_model.pkl"
)

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

model = load_model()

# ==============================
# Header
# ==============================

st.markdown("""
<div class="hero">
    <h1>🌿 Smart Food Freshness Predictor</h1>
    <p>
        Intelligent food freshness classification
        using Machine Learning.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<p style="color:#60745F; font-size:16px;">
Enter the environmental conditions of your product
to predict its freshness classification.
</p>
""", unsafe_allow_html=True)

# ==============================
# Input Section
# ==============================

st.markdown(
    '<div class="section-title">🍃 Product Information</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    fruit = st.selectbox(
        "Select Product",
        ["Banana", "Orange", "Pineapple", "Tomato"]
    )

    temp = st.number_input(
        "Temperature",
        min_value=0.0,
        max_value=50.0,
        value=23.0
    )

with col2:
    humidity = st.number_input(
        "Humidity (%)",
        min_value=0.0,
        max_value=100.0,
        value=90.0
    )

    light = st.number_input(
        "Light (Fux)",
        min_value=0.0,
        value=25.0
    )

co2 = st.number_input(
    "CO2 (pmm)",
    min_value=0.0,
    value=320.0
)

st.markdown("---")


# ==============================
# Prediction
# ==============================

if st.button("🌱 Predict Freshness"):

    input_data = pd.DataFrame([{
        "Fruit": fruit,
        "Temp": temp,
        "Humid (%)": humidity,
        "Light (Fux)": light,
        "CO2 (pmm)": co2
    }])

    prediction = model.predict(input_data)[0]
    probabilities = model.predict_proba(input_data)[0]
    classes = model.classes_

    # Save prediction history

    probability_map = dict(zip(classes, probabilities))

    history_record = {
        "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Fruit": fruit,
        "Temperature": temp,
        "Humidity": humidity,
        "Light": light,
        "CO2": co2,
        "Prediction": prediction,
        "GOOD_Probability": round(
            float(probability_map.get("GOOD", 0)) * 100, 2
        ),
        "BAD_Probability": round(
            float(probability_map.get("BAD", 0)) * 100, 2
        )
    }

    history_path = (
        Path(__file__).parent
        / "data"
        / "processed"
        / "prediction_history.csv"
    )

    history_path.parent.mkdir(parents=True, exist_ok=True)

    pd.DataFrame([history_record]).to_csv(
        history_path,
        mode="a",
        header=not history_path.exists(),
        index=False
    )

    st.markdown(
        '<div class="section-title">📊 Prediction Results</div>',
        unsafe_allow_html=True
    )

    if prediction == "GOOD":
        st.success("🌿 GOOD - Product classified as Fresh")
    else:
        st.warning("🍂 BAD - Product classified as Not Fresh")

    prob_df = pd.DataFrame({
        "Class": classes,
        "Probability": probabilities * 100
    })

    metric_cols = st.columns(len(classes))

    for i, row in prob_df.iterrows():
        metric_cols[i].metric(
            label=row["Class"],
            value=f'{row["Probability"]:.2f}%'
        )

    fig = px.bar(
        prob_df,
        x="Class",
        y="Probability",
        color="Class",
        text="Probability",
        title="Freshness Prediction Probabilities",
        color_discrete_map={
            "GOOD": "#4D8B58",
            "BAD": "#D18B54"
        }
    )

    fig.update_traces(
        texttemplate="%{text:.1f}%",
        textposition="outside"
    )

    fig.update_layout(
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        font_color="#183D28",
        yaxis_title="Probability (%)",
        xaxis_title="Classification",
        yaxis_range=[0, 110],
        showlegend=False
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Probabilities are model estimates, not a guarantee "
        "of actual product freshness."
    )


# ==============================
# Footer
# ==============================

st.markdown("---")

st.markdown("""
<div style="text-align:center; color:#71816D; padding:15px;">
    🌿 Smart Food Freshness Predictor
    <br>
    <small>Machine Learning Project | Random Forest</small>
</div>
""", unsafe_allow_html=True)

# ==============================

# Prediction History
# ==============================

st.markdown("---")

st.markdown(
    '<div class="section-title">📋 Prediction History</div>',
    unsafe_allow_html=True
)

history_path = (
    Path(__file__).parent
    / "data"
    / "processed"
    / "prediction_history.csv"
)

if history_path.exists():

    history_df = pd.read_csv(history_path)

    history_df["Date"] = pd.to_datetime(
        history_df["Date"]
    ).dt.date

    # Date Filter
    st.markdown("### 📅 Filter Predictions")

    selected_date = st.date_input(
        "Select Date",
        value=max(history_df["Date"])
    )

    filtered_history = history_df[
        history_df["Date"] == selected_date
    ]

    st.write(
        f"Predictions on selected date: {len(filtered_history)}"
    )

    # Dashboard Statistics
    st.markdown("### 📊 Prediction Analytics")

    total_predictions = len(history_df)

    good_count = (
        history_df["Prediction"] == "GOOD"
    ).sum()

    bad_count = (
        history_df["Prediction"] == "BAD"
    ).sum()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Predictions", total_predictions)
    col2.metric("GOOD Products", int(good_count))
    col3.metric("BAD Products", int(bad_count))

    # Classification Distribution
    st.markdown("#### Classification Distribution")

    distribution = pd.DataFrame({
        "Class": ["GOOD", "BAD"],
        "Count": [good_count, bad_count]
    })

    fig_history = px.pie(
        distribution,
        names="Class",
        values="Count",
        hole=0.45,
        color="Class",
        color_discrete_map={
            "GOOD": "#4D8B58",
            "BAD": "#D18B54"
        }
    )

    fig_history.update_traces(
        textinfo="label+percent",
        textposition="inside",
        insidetextfont=dict(color="white", size=16)
    )

    fig_history.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#183D28", size=14)
    )

    st.plotly_chart(
        fig_history,
        use_container_width=True
    )

    # Predictions by Fruit
    st.markdown("#### 🍊 Predictions by Fruit")

    fruit_counts = (
        history_df["Fruit"]
        .value_counts()
        .reset_index()
    )

    fruit_counts.columns = ["Fruit", "Count"]

    fig_fruit = px.bar(
        fruit_counts,
        x="Fruit",
        y="Count",
        text="Count",
        color="Fruit"
    )

    fig_fruit.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#183D28", size=14),
        xaxis_title="Fruit Type",
        yaxis_title="Number of Predictions"
    )

    st.plotly_chart(
        fig_fruit,
        use_container_width=True
    )

    # Filtered History Table
    st.markdown("#### 📋 Filtered Records")

    st.dataframe(
        filtered_history,
        use_container_width=True,
        hide_index=True
    )

    # Download History
    csv_data = history_df.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="📥 Download Prediction History",
        data=csv_data,
        file_name="prediction_history.csv",
        mime="text/csv"
    )

else:
    st.info("No prediction history available yet.")
