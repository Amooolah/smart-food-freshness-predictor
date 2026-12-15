# 🌱 Smart Food Freshness Predictor

## 📌 Project Overview

Smart Food Freshness Predictor is a Machine Learning project designed to classify the freshness condition of fruits and vegetables into two categories: **GOOD** and **BAD**.

The system analyzes environmental sensor data, including temperature, humidity, light intensity, and CO₂ levels, to predict the condition of food products.

The project also includes an interactive dashboard built with Streamlit to display predictions, analytics, and prediction history.

## 🎯 Project Objectives

- Predict food freshness conditions using Machine Learning.
- Analyze environmental factors affecting food freshness.
- Provide an interactive dashboard for real-time predictions.
- Store and visualize prediction history.
- Support better food quality monitoring.

## 📊 Dataset Description

The dataset contains 10,995 original records and includes the following features:

| Feature | Description |
|---|---|
| Fruit | Fruit or produce type |
| Temp | Temperature |
| Humid (%) | Humidity |
| Light (Fux) | Light intensity |
| CO2 (pmm) | CO₂ level |
| Class | Freshness condition (GOOD/BAD) |

## 🧹 Data Preprocessing

The preprocessing stage included:

- Handling inconsistent class labels.
- Removing duplicate records.
- Checking missing values.
- Preparing categorical and numerical features.
- Encoding the fruit category for Machine Learning.

After preprocessing, the dataset contained **8,115 records**.

## 🤖 Machine Learning Model

The project uses a **Random Forest Classifier** with a Scikit-learn Pipeline.

The pipeline includes:
- One-Hot Encoding for categorical features.
- Numerical feature processing.
- Random Forest classification.

## 📈 Model Evaluation

The model achieved the following results on the test dataset:

| Metric | Result |
|---|---:|
| Accuracy | 99.82% |
| Cross-validation Mean Accuracy | 99.78% |

The model was evaluated using a train-test split and 5-fold cross-validation.

## 📊 Interactive Dashboard

The application is developed using Streamlit and includes:

- Fruit selection and environmental inputs.
- GOOD/BAD freshness predictions.
- Prediction probability visualization.
- Prediction history stored in CSV.
- Dashboard statistics.
- Classification distribution chart.
- Predictions by fruit type.
- Date filtering.
- CSV export functionality.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Plotly
- Joblib
- VS Code

## 📁 Project Structure

```text
smart-food-freshness-predictor/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   └── freshness_model.pkl
│
├── src/
├── notebooks/
├── reports/
├── database/
├── dashboard/
└── web/
```

## ⚙️ Installation and Usage

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd smart-food-freshness-predictor
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

## ⚠️ Limitations

- The current model classifies freshness into GOOD and BAD categories.
- It does not estimate the exact remaining shelf life in days.
- Model performance should be validated using independent external datasets.
- Predictions depend on the quality and characteristics of the training dataset.

## 📸 Project Screenshots

### Screenshot 1
![Screenshot 1](screenshots/photo_1_2026-12-15_19-44-16.jpg)

### Screenshot 2
![Screenshot 2](screenshots/photo_2_2026-12-15_19-44-16.jpg)

### Screenshot 3
![Screenshot 3](screenshots/photo_2026-12-15_19-36-32.jpg)

### Screenshot 4
![Screenshot 4](screenshots/photo_4_2026-12-15_19-44-16.jpg)

### Screenshot 5
![Screenshot 5](screenshots/photo_6_2026-12-15_19-44-16.jpg)

### Screenshot 6
![Screenshot 6](screenshots/photo_8_2026-12-15_19-44-16.jpg)

### Screenshot 7
![Screenshot 7](screenshots/photo_10_2026-12-15_19-44-16.jpg)

### Screenshot 8
![Screenshot 8](screenshots/photo_11_2026-12-15_19-44-16.jpg)

### Screenshot 9
![ Screenshot 9](screenshots/photo_2026-12-15_20-23-15.jpg)

## 🚀 How to Run the Project

### 1. Clone the Repository
git clone https://github.com/Amooolah/smart-food-freshness-predictor.git

### 2. Navigate to the Project Folder
cd smart-food-freshness-predictor

### 3. Install Dependencies
pip install -r requirements.txt

### 4. Run the Application
streamlit run app.py

## 📊 Model Performance

The Random Forest model was evaluated using a stratified train-test split and 5-fold cross-validation.

| Metric | Result |
|---|---:|
| Test Accuracy | 99.82% |
| 5-Fold Cross-Validation Accuracy | 99.78% |
| Cross-Validation Standard Deviation | 0.24% |
| Training Samples | 6,492 |
| Testing Samples | 1,623 |

The model demonstrated consistent classification performance in distinguishing between GOOD and BAD food products across the evaluation folds.

*Note: Performance results are based on the available dataset and may vary when applied to new data or real-world storage conditions.*

## 🛠️ Technologies Used

- **Python** – Programming Language
- **Streamlit** – Interactive Web Application
- **Pandas** – Data Manipulation
- **NumPy** – Numerical Computing
- **Scikit-learn** – Machine Learning
- **Joblib** – Model Saving and Loading
- **Plotly** – Interactive Data Visualization
- **Openpyxl** – Excel Data Processing
- **Git & GitHub** – Version Control

## 👩‍💻 Author

Machine Learning & Data Science Project

**Smart Food Freshness Predictor**

