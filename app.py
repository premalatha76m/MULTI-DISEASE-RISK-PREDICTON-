# ============================================================
# MULTI DISEASE PREDICTION SYSTEM
# Flask + SQLite + Machine Learning
# SHAP + LIME + Counterfactual + Prediction History
# English + Tamil
# ============================================================

import os
import time
import sqlite3
import warnings

import joblib
import numpy as np
import pandas as pd

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import shap

from lime.lime_tabular import LimeTabularExplainer

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash,
    jsonify
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from translations import TRANSLATIONS


# ============================================================
# WARNINGS
# ============================================================

warnings.filterwarnings("ignore")


# ============================================================
# FLASK APP
# ============================================================

app = Flask(__name__)

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "multi-disease-prediction-secret-key"
)


# ============================================================
# DIRECTORIES
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

DATABASE = os.path.join(
    BASE_DIR,
    "database.db"
)

MODEL_DIR = os.path.join(
    BASE_DIR,
    "models"
)

EXPLANATION_DIR = os.path.join(
    BASE_DIR,
    "static",
    "explanations"
)

os.makedirs(
    MODEL_DIR,
    exist_ok=True
)

os.makedirs(
    EXPLANATION_DIR,
    exist_ok=True
)


# ============================================================
# DATABASE
# ============================================================

def get_db():

    connection = sqlite3.connect(
        DATABASE,
        timeout=10
    )

    connection.row_factory = sqlite3.Row

    connection.execute(
        "PRAGMA foreign_keys = ON"
    )

    return connection


def create_tables():

    connection = get_db()

    try:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                created_at TIMESTAMP
                    DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,

                user_id INTEGER NOT NULL,

                disease TEXT NOT NULL,

                prediction TEXT NOT NULL,

                risk REAL DEFAULT 0,

                created_at TIMESTAMP
                    DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (user_id)
                    REFERENCES users(id)
                    ON DELETE CASCADE
            )
        """)

        connection.commit()

        print("Database tables created successfully.")

    except sqlite3.Error as error:

        print(
            "DATABASE ERROR:",
            repr(error)
        )

    finally:

        connection.close()


# Create database automatically
create_tables()


def ensure_prediction_risk_column():
    """Add the risk column when an older database is used."""
    connection = get_db()
    try:
        columns = connection.execute(
            "PRAGMA table_info(predictions)"
        ).fetchall()

        column_names = {row["name"] for row in columns}

        if "risk" not in column_names:
            connection.execute(
                "ALTER TABLE predictions ADD COLUMN risk REAL DEFAULT 0"
            )
            connection.commit()
            print("Added missing predictions.risk column.")

    except sqlite3.Error as error:
        print("RISK COLUMN MIGRATION ERROR:", repr(error))
    finally:
        connection.close()


ensure_prediction_risk_column()


# ============================================================
# MODEL LOADING
# ============================================================

def load_model(filename):

    path = os.path.join(
        MODEL_DIR,
        filename
    )

    if not os.path.exists(path):

        print(
            "WARNING - MODEL NOT FOUND:",
            path
        )

        return None

    try:

        model = joblib.load(path)

        print(
            "Loaded model:",
            filename
        )

        return model

    except Exception as error:

        print(
            "MODEL LOAD ERROR:",
            filename,
            repr(error)
        )

        return None


# ============================================================
# LOAD MODELS
# ============================================================

diabetes_model = load_model(
    "diabetes.pkl"
)

diabetes_scaler = load_model(
    "diabetes_scaler.pkl"
)

heart_model = load_model(
    "heart.pkl"
)

heart_scaler = load_model(
    "heart_scaler.pkl"
)

cancer_model = load_model(
    "cancer.pkl"
)

cancer_scaler = load_model(
    "cancer_scaler.pkl"
)


# ============================================================
# FEATURE NAMES
# ============================================================

DIABETES_FEATURES = [

    "Pregnancies",
    "Glucose",
    "Blood Pressure",
    "Skin Thickness",
    "Insulin",
    "BMI",
    "Diabetes Pedigree Function",
    "Age"

]


HEART_FEATURES = [

    "Age",
    "Sex",
    "Chest Pain",
    "Resting Blood Pressure",
    "Cholesterol",
    "Fasting Blood Sugar",
    "Resting ECG",
    "Maximum Heart Rate",
    "Exercise Angina",
    "ST Depression",
    "Slope",
    "CA",
    "Thal"

]


CANCER_FEATURES = [

    "Radius Mean",
    "Texture Mean",
    "Perimeter Mean",
    "Area Mean",
    "Smoothness Mean",
    "Compactness Mean",
    "Concavity Mean",
    "Concave Points Mean",
    "Symmetry Mean",
    "Fractal Dimension Mean",

    "Radius SE",
    "Texture SE",
    "Perimeter SE",
    "Area SE",
    "Smoothness SE",
    "Compactness SE",
    "Concavity SE",
    "Concave Points SE",
    "Symmetry SE",
    "Fractal Dimension SE",

    "Radius Worst",
    "Texture Worst",
    "Perimeter Worst",
    "Area Worst",
    "Smoothness Worst",
    "Compactness Worst",
    "Concavity Worst",
    "Concave Points Worst",
    "Symmetry Worst",
    "Fractal Dimension Worst"

]


CANCER_FORM_FEATURES = [

    "radius_mean",
    "texture_mean",
    "perimeter_mean",
    "area_mean",
    "smoothness_mean",
    "compactness_mean",
    "concavity_mean",
    "concave_points_mean",
    "symmetry_mean",
    "fractal_dimension_mean",

    "radius_se",
    "texture_se",
    "perimeter_se",
    "area_se",
    "smoothness_se",
    "compactness_se",
    "concavity_se",
    "concave_points_se",
    "symmetry_se",
    "fractal_dimension_se",

    "radius_worst",
    "texture_worst",
    "perimeter_worst",
    "area_worst",
    "smoothness_worst",
    "compactness_worst",
    "concavity_worst",
    "concave_points_worst",
    "symmetry_worst",
    "fractal_dimension_worst"

]


# ============================================================
# RESULT / HISTORY TRANSLATIONS
# ============================================================

RESULT_TRANSLATIONS = {

    "English": {
        "prediction_result": "Prediction Result",
        "prediction": "Prediction",
        "risk_percentage": "Risk Percentage",
        "reasons_for_prediction": "Reasons for Prediction",
        "recommended_foods": "Recommended Foods",
        "foods_to_avoid": "Foods to Avoid",
        "exercise_suggestions": "Exercise Suggestions",
        "medical_advice": "Medical Advice",
        "prediction_history": "Prediction History",
        "prediction_records": "Prediction Records",
        "risk_trend": "Risk Trend",
        "risk_prediction_history": "Risk Prediction History",
        "disease_prediction_distribution": "Disease Prediction Distribution",
        "total_predictions": "Total Predictions",
        "diabetes": "Diabetes",
        "heart_disease": "Heart Disease",
        "breast_cancer": "Breast Cancer",
        "disease": "Disease",
        "result": "Result",
        "risk": "Risk",
        "date": "Date",
        "all": "All",
        "no_prediction_history": "No Prediction History",
        "no_predictions_message": "You have not made any disease predictions yet.",
        "shap_explanation": "SHAP Explanation",
        "lime_explanation": "LIME Explanation",
        "counterfactual_explanation": "Counterfactual Explanation",
        "shap_waterfall": "SHAP Waterfall Explanation",
        "shap_feature_importance": "SHAP Feature Importance",
        "feature_contributions": "Feature Contributions",
        "back_to_dashboard": "Back to Dashboard",
        "view_history": "View History",
        "new_prediction": "New Prediction",
        "diabetic": "Diabetic",
        "not_diabetic": "Not Diabetic",
        "heart_disease_detected": "Heart Disease Detected",
        "healthy": "Healthy",
        "malignant": "Malignant",
        "benign": "Benign",
        "risk_percentage_chart": "Risk Percentage",
        "no_data": "No data",
    },

    "Tamil": {
        "prediction_result": "கணிப்பு முடிவு",
        "prediction": "கணிப்பு",
        "risk_percentage": "அபாய சதவீதம்",
        "reasons_for_prediction": "கணிப்பிற்கான காரணங்கள்",
        "recommended_foods": "பரிந்துரைக்கப்படும் உணவுகள்",
        "foods_to_avoid": "தவிர்க்க வேண்டிய உணவுகள்",
        "exercise_suggestions": "உடற்பயிற்சி பரிந்துரைகள்",
        "medical_advice": "மருத்துவ ஆலோசனை",
        "prediction_history": "கணிப்பு வரலாறு",
        "prediction_records": "கணிப்பு பதிவுகள்",
        "risk_trend": "அபாய போக்கு",
        "risk_prediction_history": "அபாய கணிப்பு வரலாறு",
        "disease_prediction_distribution": "நோய் கணிப்பு பகிர்வு",
        "total_predictions": "மொத்த கணிப்புகள்",
        "diabetes": "நீரிழிவு",
        "heart_disease": "இதய நோய்",
        "breast_cancer": "மார்பக புற்றுநோய்",
        "disease": "நோய்",
        "result": "முடிவு",
        "risk": "அபாயம்",
        "date": "தேதி",
        "all": "அனைத்தும்",
        "no_prediction_history": "கணிப்பு வரலாறு இல்லை",
        "no_predictions_message": "நீங்கள் இன்னும் எந்த நோய் கணிப்பையும் செய்யவில்லை.",
        "shap_explanation": "SHAP விளக்கம்",
        "lime_explanation": "LIME விளக்கம்",
        "counterfactual_explanation": "மாற்று நிலை விளக்கம்",
        "shap_waterfall": "SHAP Waterfall விளக்கம்",
        "shap_feature_importance": "SHAP அம்ச முக்கியத்துவம்",
        "feature_contributions": "அம்சங்களின் பங்களிப்புகள்",
        "back_to_dashboard": "முகப்புக்குத் திரும்பு",
        "view_history": "வரலாற்றைக் காண்க",
        "new_prediction": "புதிய கணிப்பு",
        "diabetic": "நீரிழிவு உள்ளது",
        "not_diabetic": "நீரிழிவு இல்லை",
        "heart_disease_detected": "இதய நோய் கண்டறியப்பட்டது",
        "healthy": "ஆரோக்கியமான நிலை",
        "malignant": "புற்றுநோய் பாதிப்பு உள்ளது",
        "benign": "புற்றுநோய் பாதிப்பு இல்லை",
        "risk_percentage_chart": "அபாய சதவீதம்",
        "no_data": "தரவு இல்லை",
    }
}


# Dynamic English result sentences -> Tamil.
# The prediction is stored in the database in English, while the
# result page displays the selected language.
DYNAMIC_TAMIL = {
    "The submitted blood glucose value is very high.": "கொடுக்கப்பட்ட இரத்த குளுக்கோஸ் அளவு மிகவும் அதிகமாக உள்ளது.",
    "The submitted blood glucose value is elevated.": "கொடுக்கப்பட்ட இரத்த குளுக்கோஸ் அளவு அதிகமாக உள்ளது.",
    "The submitted BMI is in a high range.": "கொடுக்கப்பட்ட BMI அளவு அதிக வரம்பில் உள்ளது.",
    "The submitted blood pressure value is elevated.": "கொடுக்கப்பட்ட இரத்த அழுத்த அளவு அதிகமாக உள்ளது.",
    "The submitted insulin value is relatively high.": "கொடுக்கப்பட்ட இன்சுலின் அளவு ஒப்பீட்டளவில் அதிகமாக உள்ளது.",
    "The diabetes pedigree value indicates familial risk.": "நீரிழிவு மரபியல் குறியீட்டு மதிப்பு குடும்ப அபாயத்தை காட்டுகிறது.",
    "Age is an important risk factor for type 2 diabetes.": "வயது Type 2 நீரிழிவுக்கான முக்கிய அபாய காரணியாகும்.",
    "The number of pregnancies may contribute to metabolic risk.": "கர்ப்பங்களின் எண்ணிக்கை உடலின் மாற்றச்செயல்முறை அபாயத்திற்கு பங்களிக்கக்கூடும்.",
    "The model identified a feature pattern associated with diabetes.": "நீரிழிவு நோயுடன் தொடர்புடைய அம்சங்களின் ஒரு குறிப்பிட்ட முறையை மாதிரி கண்டறிந்துள்ளது.",
    "The submitted feature pattern was classified as negative by the model.": "கொடுக்கப்பட்ட அம்சங்களின் அடிப்படையில் மாதிரி எதிர்மறையான முடிவை வழங்கியுள்ளது.",
    "The model did not identify a diabetes-positive pattern.": "கொடுக்கப்பட்ட அம்சங்களில் நீரிழிவு நோய்க்கான நேர்மறையான முறையை மாதிரி கண்டறியவில்லை.",
    "Choose vegetables and fibre-rich foods.": "காய்கறிகள் மற்றும் நார்ச்சத்து நிறைந்த உணவுகளை தேர்வு செய்யுங்கள்.",
    "Choose whole grains such as oats and brown rice.": "ஓட்ஸ் மற்றும் பழுப்பு அரிசி போன்ற முழு தானியங்களை தேர்வு செய்யுங்கள்.",
    "Include beans and lentils.": "பீன்ஸ் மற்றும் பருப்பு வகைகளை உணவில் சேர்த்துக்கொள்ளுங்கள்.",
    "Limit sugar-sweetened beverages.": "சர்க்கரை சேர்க்கப்பட்ட பானங்களை குறைக்கவும்.",
    "Limit foods high in added sugar.": "சேர்க்கப்பட்ட சர்க்கரை அதிகம் உள்ள உணவுகளை குறைக்கவும்.",
    "Reduce highly processed and fried foods.": "அதிகமாக பதப்படுத்தப்பட்ட மற்றும் பொரித்த உணவுகளை குறைக்கவும்.",
    "Regular walking when medically appropriate.": "மருத்துவ ரீதியாக ஏற்றதாக இருந்தால் வழக்கமான நடைப்பயிற்சி செய்யுங்கள்.",
    "Suitable aerobic activity when appropriate.": "உடல்நிலைக்கு ஏற்ற ஏரோபிக் உடற்பயிற்சியை செய்யலாம்.",
    "Gentle stretching or yoga.": "மெதுவான நீட்டிப்பு பயிற்சி அல்லது யோகா செய்யலாம்.",
    "This is a machine learning prediction, not a medical diagnosis. Consult a qualified healthcare professional for medical evaluation.": "இது இயந்திர கற்றல் அடிப்படையிலான கணிப்பு மட்டுமே; மருத்துவ நோயறிதல் அல்ல. மருத்துவ மதிப்பீட்டிற்காக தகுதியான மருத்துவரை அணுகவும்.",
    "The model identified a feature pattern associated with increased cardiovascular risk.": "அதிகரித்த இதயநோய் அபாயத்துடன் தொடர்புடைய அம்சங்களின் ஒரு முறையை மாதிரி கண்டறிந்துள்ளது.",
    "Age is an important cardiovascular risk factor.": "வயது இதயநோய்க்கான முக்கியமான அபாய காரணியாகும்.",
    "The resting blood pressure value is elevated.": "ஓய்வு நிலையில் உள்ள இரத்த அழுத்த மதிப்பு அதிகமாக உள்ளது.",
    "The cholesterol value is in a high range.": "கொலஸ்ட்ரால் அளவு அதிக வரம்பில் உள்ளது.",
    "The maximum heart rate value is relatively low.": "அதிகபட்ச இதயத் துடிப்பு மதிப்பு ஒப்பீட்டளவில் குறைவாக உள்ளது.",
    "The ST depression value is elevated.": "ST depression மதிப்பு அதிகமாக உள்ளது.",
    "The CA feature has a non-zero value.": "CA அம்சத்தில் பூஜ்ஜியமற்ற மதிப்பு உள்ளது.",
    "The model did not classify the submitted feature pattern as heart disease.": "கொடுக்கப்பட்ட அம்சங்களின் அடிப்படையில் மாதிரி இதயநோய் இருப்பதாக வகைப்படுத்தவில்லை.",
    "The submitted features resulted in a negative model classification.": "கொடுக்கப்பட்ட அம்சங்களின் அடிப்படையில் மாதிரி எதிர்மறையான முடிவை வழங்கியுள்ளது.",
    "Choose vegetables and leafy greens.": "காய்கறிகள் மற்றும் கீரைகளை தேர்வு செய்யுங்கள்.",
    "Include fruits in balanced portions.": "பழங்களை சரியான அளவில் உணவில் சேர்த்துக்கொள்ளுங்கள்.",
    "Choose whole grains and fibre-rich foods.": "முழு தானியங்கள் மற்றும் நார்ச்சத்து நிறைந்த உணவுகளை தேர்வு செய்யுங்கள்.",
    "Choose fish and lean protein sources.": "மீன் மற்றும் குறைந்த கொழுப்பு கொண்ட புரத உணவுகளை தேர்வு செய்யுங்கள்.",
    "Reduce fast food and fried foods.": "துரித உணவுகள் மற்றும் பொரித்த உணவுகளை குறைக்கவும்.",
    "Limit processed and high-fat meats.": "பதப்படுத்தப்பட்ட மற்றும் அதிக கொழுப்பு கொண்ட இறைச்சிகளை குறைக்கவும்.",
    "Limit excessive sodium intake.": "அதிகப்படியான உப்பு உட்கொள்ளலை குறைக்கவும்.",
    "Walking at a comfortable pace when medically appropriate.": "மருத்துவ ரீதியாக ஏற்றதாக இருந்தால் வசதியான வேகத்தில் நடைப்பயிற்சி செய்யலாம்.",
    "This result is not a medical diagnosis. Please consult a qualified healthcare professional for appropriate evaluation.": "இந்த முடிவு மருத்துவ நோயறிதல் அல்ல. சரியான மருத்துவ மதிப்பீட்டிற்காக தகுதியான மருத்துவரை அணுகவும்.",
    "The model classified the submitted tumour feature pattern as malignant.": "கொடுக்கப்பட்ட கட்டி அம்சங்களின் அடிப்படையில் மாதிரி புற்றுநோய் பாதிப்பு இருப்பதாக வகைப்படுத்தியுள்ளது.",
    "Tumour measurement features contributed to the prediction.": "கட்டி அளவீட்டு அம்சங்கள் கணிப்பில் பங்களித்துள்ளன.",
    "The model evaluates combinations of tumour measurements.": "கட்டி அளவீடுகளின் பல்வேறு சேர்க்கைகளை மாதிரி மதிப்பீடு செய்கிறது.",
    "The model classified the submitted tumour feature pattern as benign.": "கொடுக்கப்பட்ட கட்டி அம்சங்களின் அடிப்படையில் மாதிரி புற்றுநோய் பாதிப்பு இல்லை என வகைப்படுத்தியுள்ளது.",
    "The analysed measurements did not produce the malignant classification.": "பகுப்பாய்வு செய்யப்பட்ட அளவீடுகள் புற்றுநோய் பாதிப்பு உள்ளதாக காட்டவில்லை.",
    "The combined tumour measurements resulted in a benign model prediction.": "கட்டி அளவீடுகளின் சேர்க்கையின் அடிப்படையில் மாதிரி புற்றுநோய் பாதிப்பு இல்லை என கணித்துள்ளது.",
    "Eat a variety of vegetables.": "பல்வேறு வகையான காய்கறிகளை சாப்பிடுங்கள்.",
    "Include fruits as part of a balanced diet.": "சமச்சீர் உணவின் ஒரு பகுதியாக பழங்களை சேர்த்துக்கொள்ளுங்கள்.",
    "Limit highly processed foods.": "அதிகமாக பதப்படுத்தப்பட்ட உணவுகளை குறைக்கவும்.",
    "Walking or suitable activity when medically appropriate.": "மருத்துவ ரீதியாக ஏற்றதாக இருந்தால் நடைப்பயிற்சி அல்லது பொருத்தமான உடற்பயிற்சி செய்யலாம்.",
    "Gentle stretching or yoga when appropriate.": "உடல்நிலைக்கு ஏற்றதாக இருந்தால் மெதுவான நீட்டிப்பு பயிற்சி அல்லது யோகா செய்யலாம்.",
    "A machine learning prediction is not a confirmed cancer diagnosis. Please consult a qualified doctor or specialist for appropriate evaluation.": "இயந்திர கற்றல் கணிப்பு உறுதிப்படுத்தப்பட்ட புற்றுநோய் நோயறிதல் அல்ல. சரியான மதிப்பீட்டிற்காக தகுதியான மருத்துவர் அல்லது நிபுணரை அணுகவும்.",
    "These hypothetical input changes were found to change the model prediction.": "இந்த கற்பனை உள்ளீட்டு மாற்றங்கள் மாதிரியின் கணிப்பை மாற்றக்கூடும் என்று கண்டறியப்பட்டுள்ளது.",
    "Counterfactual explanation could not be generated.": "மாற்று நிலை விளக்கத்தை உருவாக்க முடியவில்லை.",
    "Model is not available.": "மாதிரி கிடைக்கவில்லை.",
}


def translate_result_content(value):
    """Translate dynamic result values only when Tamil is selected."""

    if session.get("language", "English") != "Tamil":
        return value

    if isinstance(value, str):
        return DYNAMIC_TAMIL.get(value, value)

    if isinstance(value, list):
        translated = []
        for item in value:
            if isinstance(item, dict):
                new_item = dict(item)
                if "text" in new_item:
                    new_item["text"] = translate_result_content(new_item["text"])
                translated.append(new_item)
            else:
                translated.append(translate_result_content(item))
        return translated

    if isinstance(value, dict):
        new_value = dict(value)
        if "message" in new_value:
            new_value["message"] = translate_result_content(new_value["message"])
        if "changes" in new_value and isinstance(new_value["changes"], list):
            new_value["changes"] = translate_result_content(new_value["changes"])
        return new_value

    return value


# ============================================================
# TRANSLATIONS
# ============================================================

@app.context_processor
def inject_translations():

    current_language = session.get(
        "language",
        "English"
    )

    if current_language not in TRANSLATIONS:

        current_language = "English"

    # Keep all existing translations from translations.py and add
    # result/history translations from this app.py.
    template_translations = dict(
        TRANSLATIONS.get(
            current_language,
            TRANSLATIONS["English"]
        )
    )

    template_translations.update(
        RESULT_TRANSLATIONS.get(
            current_language,
            RESULT_TRANSLATIONS["English"]
        )
    )

    return {

        "t": template_translations,

        "current_language": current_language

    }


# ============================================================
# LANGUAGE
# ============================================================

@app.route(
    "/set-language",
    methods=["GET", "POST"]
)
@app.route(
    "/set-language/<language>",
    methods=["GET"]
)
def set_language(language=None):

    if language:

        selected_language = language

    else:

        selected_language = request.form.get(
            "language",
            "English"
        )

    if selected_language not in TRANSLATIONS:

        selected_language = "English"

    session["language"] = selected_language

    return redirect(
        request.referrer or url_for("dashboard")
    )


# ============================================================
# LOGIN CHECK
# ============================================================

def login_required():

    return "user_id" in session


# ============================================================
# HOME
# ============================================================

@app.route("/")
def index():

    return render_template(
        "index.html"
    )


# ============================================================
# REGISTER
# ============================================================

@app.route(
    "/register",
    methods=["GET", "POST"]
)
def register():

    if request.method == "GET":

        return render_template(
            "register.html"
        )

    name = request.form.get(
        "name",
        ""
    ).strip()

    email = request.form.get(
        "email",
        ""
    ).strip().lower()

    password = request.form.get(
        "password",
        ""
    )

    confirm_password = request.form.get(
        "confirm_password",
        ""
    )

    if not name:

        flash(
            "Please enter your name.",
            "danger"
        )

        return redirect(
            url_for("register")
        )

    if not email:

        flash(
            "Please enter your email.",
            "danger"
        )

        return redirect(
            url_for("register")
        )

    if "@" not in email:

        flash(
            "Please enter a valid email.",
            "danger"
        )

        return redirect(
            url_for("register")
        )

    if len(password) < 6:

        flash(
            "Password must contain at least 6 characters.",
            "danger"
        )

        return redirect(
            url_for("register")
        )

    if password != confirm_password:

        flash(
            "Passwords do not match.",
            "danger"
        )

        return redirect(
            url_for("register")
        )

    connection = get_db()

    try:

        existing = connection.execute(
            """
            SELECT id
            FROM users
            WHERE email = ?
            """,
            (email,)
        ).fetchone()

        if existing:

            flash(
                "Email already registered.",
                "warning"
            )

            return redirect(
                url_for("register")
            )

        hashed_password = generate_password_hash(
            password
        )

        connection.execute(
            """
            INSERT INTO users
            (
                name,
                email,
                password
            )
            VALUES (?, ?, ?)
            """,
            (
                name,
                email,
                hashed_password
            )
        )

        connection.commit()

        flash(
            "Registration successful. Please login.",
            "success"
        )

        return redirect(
            url_for("login")
        )

    except sqlite3.Error as error:

        print(
            "REGISTER ERROR:",
            repr(error)
        )

        flash(
            "Registration failed.",
            "danger"
        )

        return redirect(
            url_for("register")
        )

    finally:

        connection.close()


# ============================================================
# LOGIN
# ============================================================

@app.route(
    "/login",
    methods=["GET", "POST"]
)
def login():

    if request.method == "GET":

        return render_template(
            "login.html"
        )

    email = request.form.get(
        "email",
        ""
    ).strip().lower()

    password = request.form.get(
        "password",
        ""
    )

    if not email or not password:

        flash(
            "Please enter email and password.",
            "danger"
        )

        return redirect(
            url_for("login")
        )

    connection = get_db()

    try:

        user = connection.execute(
            """
            SELECT
                id,
                name,
                email,
                password
            FROM users
            WHERE email = ?
            """,
            (email,)
        ).fetchone()

    except sqlite3.Error as error:

        print(
            "LOGIN DATABASE ERROR:",
            repr(error)
        )

        user = None

    finally:

        connection.close()

    if user is None:

        flash(
            "Invalid email or password.",
            "danger"
        )

        return redirect(
            url_for("login")
        )

    try:

        valid_password = check_password_hash(
            user["password"],
            password
        )

    except Exception:

        valid_password = False

    if not valid_password:

        flash(
            "Invalid email or password.",
            "danger"
        )

        return redirect(
            url_for("login")
        )

    language = session.get(
        "language",
        "English"
    )

    session.clear()

    session["language"] = language

    session["user_id"] = user["id"]

    session["user"] = user["name"]

    session["email"] = user["email"]

    return redirect(
        url_for("dashboard")
    )


# ============================================================
# DASHBOARD
# ============================================================

@app.route("/dashboard")
def dashboard():

    if not login_required():

        flash(
            "Please login to continue.",
            "warning"
        )

        return redirect(
            url_for("login")
        )

    return render_template(
        "dashboard.html",
        name=session.get(
            "user",
            "User"
        )
    )


# ============================================================
# PROFILE
# ============================================================

@app.route("/profile")
def profile():

    if not login_required():

        return redirect(
            url_for("login")
        )

    connection = get_db()

    try:

        user = connection.execute(
            """
            SELECT
                id,
                name,
                email,
                created_at
            FROM users
            WHERE id = ?
            """,
            (session["user_id"],)
        ).fetchone()

        if user is None:

            session.clear()

            return redirect(
                url_for("login")
            )

        total_predictions = connection.execute(
            """
            SELECT COUNT(*) AS count
            FROM predictions
            WHERE user_id = ?
            """,
            (session["user_id"],)
        ).fetchone()["count"]

        diabetes_predictions = connection.execute(
            """
            SELECT COUNT(*) AS count
            FROM predictions
            WHERE user_id = ?
            AND disease = 'Diabetes'
            """,
            (session["user_id"],)
        ).fetchone()["count"]

        heart_predictions = connection.execute(
            """
            SELECT COUNT(*) AS count
            FROM predictions
            WHERE user_id = ?
            AND disease = 'Heart Disease'
            """,
            (session["user_id"],)
        ).fetchone()["count"]

        cancer_predictions = connection.execute(
            """
            SELECT COUNT(*) AS count
            FROM predictions
            WHERE user_id = ?
            AND disease = 'Breast Cancer'
            """,
            (session["user_id"],)
        ).fetchone()["count"]

        return render_template(
            "profile.html",

            user_name=user["name"],

            user_email=user["email"],

            account_created=user["created_at"],

            total_predictions=total_predictions,

            diabetes_predictions=diabetes_predictions,

            heart_predictions=heart_predictions,

            cancer_predictions=cancer_predictions
        )

    except sqlite3.Error as error:

        print(
            "PROFILE ERROR:",
            repr(error)
        )

        return redirect(
            url_for("dashboard")
        )

    finally:

        connection.close()


# ============================================================
# SETTING ROUTE
# ============================================================
# IMPORTANT:
# Your history.html may contain url_for('setting').
# You said you DON'T have setting.html.
# Therefore this route redirects to profile instead of
# trying to render setting.html.

@app.route("/setting")
def setting():

    if not login_required():

        return redirect(
            url_for("login")
        )

    return redirect(
        url_for("profile")
    )


# Optional plural route
@app.route("/settings")
def settings():

    if not login_required():

        return redirect(
            url_for("login")
        )

    return redirect(
        url_for("profile")
    )


# ============================================================
# INPUT HELPERS
# ============================================================

def get_float(form, field):

    value = form.get(
        field,
        ""
    ).strip()

    if value == "":

        raise ValueError(
            f"{field} is required."
        )

    try:

        return float(value)

    except (ValueError, TypeError):

        raise ValueError(
            f"Invalid value for {field}."
        )


def validate_range(
    value,
    field,
    minimum,
    maximum
):

    if value < minimum or value > maximum:

        raise ValueError(
            f"{field} must be between "
            f"{minimum} and {maximum}."
        )


# ============================================================
# SAVE PREDICTION
# ============================================================

def save_prediction(
    disease,
    prediction,
    risk
):

    user_id = session.get(
        "user_id"
    )

    if not user_id:

        return False

    connection = get_db()

    try:

        connection.execute(
            """
            INSERT INTO predictions
            (
                user_id,
                disease,
                prediction,
                risk
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                user_id,
                disease,
                prediction,
                risk
            )
        )

        connection.commit()

        return True

    except sqlite3.Error as error:

        print(
            "SAVE PREDICTION ERROR:",
            repr(error)
        )

        return False

    finally:

        connection.close()


# ============================================================
# PROBABILITY
# ============================================================

def get_model_probabilities(
    model,
    test_data
):

    if model is None:

        return None

    try:

        if hasattr(
            model,
            "predict_proba"
        ):

            probabilities = model.predict_proba(
                test_data
            )

            probabilities = np.asarray(
                probabilities,
                dtype=float
            )

            if probabilities.ndim == 1:

                probabilities = probabilities.reshape(
                    1,
                    -1
                )

            return probabilities[0]

        if hasattr(
            model,
            "decision_function"
        ):

            decision = model.decision_function(
                test_data
            )

            decision = np.asarray(
                decision,
                dtype=float
            )

            decision = np.ravel(
                decision
            )

            if len(decision) == 1:

                score = np.clip(
                    decision[0],
                    -50,
                    50
                )

                positive_probability = (
                    1 /
                    (
                        1 +
                        np.exp(-score)
                    )
                )

                return np.array(
                    [
                        1 - positive_probability,
                        positive_probability
                    ]
                )

            exp_values = np.exp(
                decision -
                np.max(decision)
            )

            return (
                exp_values /
                exp_values.sum()
            )

    except Exception as error:

        print(
            "PROBABILITY ERROR:",
            repr(error)
        )

    return None


# ============================================================
# RISK
# ============================================================

def calculate_risk(
    model,
    test_data
):

    probabilities = get_model_probabilities(
        model,
        test_data
    )

    if probabilities is None:

        return 0

    try:

        classes = list(
            getattr(
                model,
                "classes_",
                [0, 1]
            )
        )

        if 1 in classes:

            positive_index = classes.index(
                1
            )

        else:

            positive_index = len(
                probabilities
            ) - 1

        risk = (
            float(
                probabilities[positive_index]
            )
            * 100
        )

        return round(
            max(
                0,
                min(
                    100,
                    risk
                )
            ),
            2
        )

    except Exception as error:

        print(
            "RISK ERROR:",
            repr(error)
        )

        return 0


# ============================================================
# COUNTERFACTUAL
# ============================================================

def create_counterfactual_explanation(
    model,
    scaler,
    features,
    feature_names,
    disease
):

    try:

        if model is None:

            return {
                "available": False,
                "found": False,
                "message": "Model is not available.",
                "changes": []
            }

        original = np.asarray(
            features,
            dtype=float
        ).reshape(-1)

        if len(original) != len(feature_names):

            raise ValueError(
                "Counterfactual feature count mismatch."
            )

        def predict_value(values):

            values = np.asarray(
                values,
                dtype=float
            ).reshape(
                1,
                -1
            )

            if scaler is not None:

                values = scaler.transform(
                    values
                )

            result = model.predict(
                values
            )[0]

            return int(result)

        original_prediction = predict_value(
            original
        )

        if original_prediction == 0:

            return {

                "available": True,

                "found": False,

                "message":
                    "The current prediction is already negative. "
                    "No prediction-changing counterfactual is required.",

                "changes": []

            }

        # ----------------------------------------------------
        # Valid ranges
        # ----------------------------------------------------

        ranges = {

            "Diabetes": [

                (0, 20),
                (1, 500),
                (1, 250),
                (0, 100),
                (0, 1000),
                (1, 100),
                (0, 5),
                (1, 120)

            ],

            "Heart Disease": [

                (1, 120),
                (0, 1),
                (0, 3),
                (50, 250),
                (50, 700),
                (0, 1),
                (0, 2),
                (50, 250),
                (0, 1),
                (0, 10),
                (0, 2),
                (0, 4),
                (0, 3)

            ],

            "Breast Cancer": [

                (0, 50),
                (0, 100),
                (0, 300),
                (0, 3000),
                (0, 1),
                (0, 1),
                (0, 1),
                (0, 1),
                (0, 1),
                (0, 1),

                (0, 10),
                (0, 10),
                (0, 100),
                (0, 1000),
                (0, 1),
                (0, 1),
                (0, 1),
                (0, 1),
                (0, 1),
                (0, 1),

                (0, 100),
                (0, 150),
                (0, 500),
                (0, 5000),
                (0, 1),
                (0, 1),
                (0, 1),
                (0, 1),
                (0, 1),
                (0, 1)

            ]

        }

        feature_ranges = ranges.get(
            disease
        )

        if feature_ranges is None:

            raise ValueError(
                "Unknown disease."
            )

        candidates = []

        percentages = [

            -0.30,
            -0.25,
            -0.20,
            -0.15,
            -0.10,
            -0.05,
             0.05,
             0.10,
             0.15,
             0.20,
             0.25,
             0.30

        ]

        for index in range(
            len(feature_names)
        ):

            current = float(
                original[index]
            )

            minimum, maximum = feature_ranges[index]

            for percentage in percentages:

                if current == 0:

                    step = (
                        maximum -
                        minimum
                    ) * 0.05

                    if percentage < 0:

                        new_value = current - step

                    else:

                        new_value = current + step

                else:

                    new_value = (
                        current *
                        (1 + percentage)
                    )

                new_value = max(
                    minimum,
                    min(
                        maximum,
                        new_value
                    )
                )

                # Integer / categorical features
                if disease == "Heart Disease":

                    if index in [
                        0,
                        1,
                        2,
                        5,
                        6,
                        8,
                        10,
                        11,
                        12
                    ]:

                        new_value = round(
                            new_value
                        )

                candidate = original.copy()

                candidate[index] = new_value

                try:

                    new_prediction = predict_value(
                        candidate
                    )

                except Exception:

                    continue

                if new_prediction == 0:

                    difference = abs(
                        new_value -
                        current
                    )

                    candidates.append({

                        "index": index,

                        "feature":
                            feature_names[index],

                        "old_value":
                            round(
                                current,
                                4
                            ),

                        "new_value":
                            round(
                                new_value,
                                4
                            ),

                        "difference":
                            round(
                                difference,
                                4
                            )

                    })

        if not candidates:

            return {

                "available": True,

                "found": False,

                "message":
                    "No simple prediction-changing "
                    "counterfactual was found.",

                "changes": []

            }

        candidates.sort(
            key=lambda x:
                x["difference"]
        )

        selected = []

        used = set()

        for candidate in candidates:

            feature = candidate["feature"]

            if feature in used:

                continue

            selected.append(
                candidate
            )

            used.add(
                feature
            )

            if len(selected) >= 5:

                break

        return {

            "available": True,

            "found": True,

            "message":
                "These hypothetical input changes "
                "were found to change the model prediction.",

            "changes": selected

        }

    except Exception as error:

        print(
            "COUNTERFACTUAL ERROR:",
            repr(error)
        )

        return {

            "available": False,

            "found": False,

            "message":
                "Counterfactual explanation could not be generated.",

            "changes": [],

            "error":
                str(error)

        }


# ============================================================
# SHAP
# ============================================================

def create_shap_explanation(
    model,
    scaler,
    features,
    feature_names,
    disease
):

    try:

        if model is None:

            return {
                "available": False,
                "waterfall": None,
                "importance": None,
                "feature_values": []
            }

        x_raw = np.asarray(
            features,
            dtype=float
        ).reshape(
            1,
            -1
        )

        if x_raw.shape[1] != len(
            feature_names
        ):

            raise ValueError(
                "SHAP feature count mismatch."
            )

        if scaler is not None:

            x_scaled = scaler.transform(
                x_raw
            )

        else:

            x_scaled = x_raw

        # ----------------------------------------------------
        # Background data
        # ----------------------------------------------------

        rng = np.random.default_rng(
            42
        )

        background_raw = np.repeat(
            x_raw,
            30,
            axis=0
        )

        scale = np.maximum(
            np.abs(x_raw),
            1.0
        )

        noise = rng.normal(
            0,
            0.05,
            background_raw.shape
        ) * scale

        background_raw = (
            background_raw +
            noise
        )

        if scaler is not None:

            background = scaler.transform(
                background_raw
            )

        else:

            background = background_raw

        # ----------------------------------------------------
        # Prediction function
        # ----------------------------------------------------

        def model_predict(data):

            data = np.asarray(
                data,
                dtype=float
            )

            if data.ndim == 1:

                data = data.reshape(
                    1,
                    -1
                )

            if hasattr(
                model,
                "predict_proba"
            ):

                return model.predict_proba(
                    data
                )

            predictions = model.predict(
                data
            )

            predictions = np.asarray(
                predictions
            )

            return np.column_stack(
                [
                    1 - predictions,
                    predictions
                ]
            )

        explainer = shap.Explainer(
            model_predict,
            background,
            feature_names=feature_names
        )

        shap_result = explainer(
            x_scaled
        )

        values = np.asarray(
            shap_result.values
        )

        base_values = np.asarray(
            shap_result.base_values
        )

        if values.ndim == 3:

            class_index = 1

            values_1d = values[
                0,
                :,
                class_index
            ]

            if base_values.ndim >= 2:

                base_value = float(
                    base_values[
                        0,
                        class_index
                    ]
                )

            else:

                base_value = float(
                    base_values.flat[0]
                )

        elif values.ndim == 2:

            values_1d = values[0]

            base_value = float(
                base_values.flat[0]
            )

        else:

            values_1d = values.reshape(
                -1
            )

            base_value = float(
                base_values.flat[0]
            )

        # ----------------------------------------------------
        # Unique filename
        # ----------------------------------------------------

        user_id = session.get(
            "user_id",
            "guest"
        )

        timestamp = int(
            time.time() * 1000
        )

        disease_name = (
            disease
            .lower()
            .replace(" ", "_")
            .replace("/", "_")
        )

        waterfall_filename = (
            f"{disease_name}_"
            f"{user_id}_"
            f"{timestamp}_"
            f"waterfall.png"
        )

        importance_filename = (
            f"{disease_name}_"
            f"{user_id}_"
            f"{timestamp}_"
            f"importance.png"
        )

        waterfall_path = os.path.join(
            EXPLANATION_DIR,
            waterfall_filename
        )

        importance_path = os.path.join(
            EXPLANATION_DIR,
            importance_filename
        )

        # ----------------------------------------------------
        # Waterfall
        # ----------------------------------------------------

        explanation = shap.Explanation(

            values=values_1d,

            base_values=base_value,

            data=x_raw[0],

            feature_names=feature_names

        )

        plt.figure(
            figsize=(10, 7)
        )

        shap.plots.waterfall(
            explanation,
            max_display=min(
                15,
                len(feature_names)
            ),
            show=False
        )

        plt.tight_layout()

        plt.savefig(
            waterfall_path,
            dpi=150,
            bbox_inches="tight"
        )

        plt.close()

        # ----------------------------------------------------
        # Importance
        # ----------------------------------------------------

        importance_df = pd.DataFrame({

            "feature":
                feature_names,

            "importance":
                np.abs(values_1d)

        })

        importance_df = (
            importance_df
            .sort_values(
                "importance",
                ascending=False
            )
            .head(15)
        )

        plt.figure(
            figsize=(10, 7)
        )

        plt.barh(
            importance_df["feature"][::-1],
            importance_df["importance"][::-1]
        )

        plt.xlabel(
            "Absolute SHAP Value"
        )

        plt.ylabel(
            "Feature"
        )

        plt.title(
            disease +
            " - SHAP Feature Importance"
        )

        plt.tight_layout()

        plt.savefig(
            importance_path,
            dpi=150,
            bbox_inches="tight"
        )

        plt.close()

        # ----------------------------------------------------
        # Feature values
        # ----------------------------------------------------

        feature_values = []

        for i, feature in enumerate(
            feature_names
        ):

            feature_values.append({

                "feature":
                    feature,

                "value":
                    round(
                        float(
                            x_raw[0][i]
                        ),
                        4
                    ),

                "shap":
                    round(
                        float(
                            values_1d[i]
                        ),
                        6
                    )

            })

        return {

            "available": True,

            "waterfall":
                url_for(
                    "static",
                    filename=(
                        "explanations/" +
                        waterfall_filename
                    )
                ),

            "importance":
                url_for(
                    "static",
                    filename=(
                        "explanations/" +
                        importance_filename
                    )
                ),

            "feature_values":
                feature_values

        }

    except Exception as error:

        print(
            "SHAP ERROR:",
            repr(error)
        )

        return {

            "available": False,

            "waterfall": None,

            "importance": None,

            "feature_values": [],

            "error":
                str(error)

        }


# ============================================================
# LIME
# ============================================================

def create_lime_explanation(
    model,
    scaler,
    features,
    feature_names,
    disease
):

    try:

        if model is None:

            return {
                "available": False,
                "html": None,
                "features": []
            }

        x_raw = np.asarray(
            features,
            dtype=float
        ).reshape(-1)

        if len(x_raw) != len(
            feature_names
        ):

            raise ValueError(
                "LIME feature count mismatch."
            )

        rng = np.random.default_rng(
            123
        )

        background = np.repeat(
            x_raw.reshape(
                1,
                -1
            ),
            100,
            axis=0
        )

        scale = np.maximum(
            np.abs(x_raw),
            1.0
        )

        variation = (
            rng.normal(
                0,
                0.05,
                background.shape
            )
            * scale
        )

        background = (
            background +
            variation
        )

        explainer = LimeTabularExplainer(

            training_data=background,

            feature_names=feature_names,

            class_names=[
                "Negative",
                "Positive"
            ],

            mode="classification",

            discretize_continuous=False,

            random_state=42

        )

        def lime_predict(data):

            data = np.asarray(
                data,
                dtype=float
            )

            if data.ndim == 1:

                data = data.reshape(
                    1,
                    -1
                )

            if scaler is not None:

                data = scaler.transform(
                    data
                )

            if hasattr(
                model,
                "predict_proba"
            ):

                return model.predict_proba(
                    data
                )

            predictions = model.predict(
                data
            )

            predictions = np.asarray(
                predictions
            )

            return np.column_stack(
                [
                    1 - predictions,
                    predictions
                ]
            )

        explanation = explainer.explain_instance(

            x_raw,

            lime_predict,

            num_features=min(
                15,
                len(feature_names)
            ),

            num_samples=300

        )

        user_id = session.get(
            "user_id",
            "guest"
        )

        timestamp = int(
            time.time() * 1000
        )

        disease_name = (
            disease
            .lower()
            .replace(" ", "_")
            .replace("/", "_")
        )

        lime_filename = (
            f"{disease_name}_"
            f"{user_id}_"
            f"{timestamp}_"
            f"lime.html"
        )

        lime_path = os.path.join(
            EXPLANATION_DIR,
            lime_filename
        )

        explanation.save_to_file(
            lime_path
        )

        lime_features = []

        for feature, weight in (
            explanation.as_list()
        ):

            lime_features.append({

                "feature":
                    feature,

                "weight":
                    round(
                        float(weight),
                        6
                    )

            })

        return {

            "available": True,

            "html":
                url_for(
                    "static",
                    filename=(
                        "explanations/" +
                        lime_filename
                    )
                ),

            "features":
                lime_features

        }

    except Exception as error:

        print(
            "LIME ERROR:",
            repr(error)
        )

        return {

            "available": False,

            "html": None,

            "features": [],

            "error":
                str(error)

        }


# ============================================================
# REASON HELPER
# ============================================================

def add_reason(
    reasons,
    emoji,
    text
):

    reasons.append({

        "emoji":
            emoji,

        "text":
            text

    })


# ============================================================
# DIABETES RESULT
# ============================================================

def diabetes_result(
    features,
    prediction_value,
    positive,
    negative
):

    reasons = []

    if prediction_value == 1:

        prediction = positive

        glucose = features[1]

        bmi = features[5]

        blood_pressure = features[2]

        insulin = features[4]

        dpf = features[6]

        age = features[7]

        pregnancies = features[0]

        if glucose >= 200:

            add_reason(
                reasons,
                "🩸",
                "The submitted blood glucose value is very high."
            )

        elif glucose >= 140:

            add_reason(
                reasons,
                "🩸",
                "The submitted blood glucose value is elevated."
            )

        if bmi >= 30:

            add_reason(
                reasons,
                "⚖️",
                "The submitted BMI is in a high range."
            )

        if blood_pressure >= 140:

            add_reason(
                reasons,
                "❤️",
                "The submitted blood pressure value is elevated."
            )

        if insulin > 180:

            add_reason(
                reasons,
                "🧪",
                "The submitted insulin value is relatively high."
            )

        if dpf > 0.5:

            add_reason(
                reasons,
                "🧬",
                "The diabetes pedigree value indicates familial risk."
            )

        if age >= 45:

            add_reason(
                reasons,
                "👤",
                "Age is an important risk factor for type 2 diabetes."
            )

        if pregnancies >= 4:

            add_reason(
                reasons,
                "👶",
                "The number of pregnancies may contribute to metabolic risk."
            )

        if not reasons:

            add_reason(
                reasons,
                "📊",
                "The model identified a feature pattern associated with diabetes."
            )

    else:

        prediction = negative

        reasons = [

            {
                "emoji": "✅",
                "text":
                    "The submitted feature pattern was classified as negative by the model."
            },

            {
                "emoji": "📊",
                "text":
                    "The model did not identify a diabetes-positive pattern."
            }

        ]

    diet = [

        {
            "emoji": "🥬",
            "text":
                "Choose vegetables and fibre-rich foods."
        },

        {
            "emoji": "🌾",
            "text":
                "Choose whole grains such as oats and brown rice."
        },

        {
            "emoji": "🌱",
            "text":
                "Include beans and lentils."
        }

    ]

    avoid = [

        {
            "emoji": "🥤",
            "text":
                "Limit sugar-sweetened beverages."
        },

        {
            "emoji": "🍬",
            "text":
                "Limit foods high in added sugar."
        },

        {
            "emoji": "🍔",
            "text":
                "Reduce highly processed and fried foods."
        }

    ]

    exercise = [

        {
            "emoji": "🚶",
            "text":
                "Regular walking when medically appropriate."
        },

        {
            "emoji": "🚴",
            "text":
                "Suitable aerobic activity when appropriate."
        },

        {
            "emoji": "🧘",
            "text":
                "Gentle stretching or yoga."
        }

    ]

    advice = (
        "This is a machine learning prediction, not a medical diagnosis. "
        "Consult a qualified healthcare professional for medical evaluation."
    )

    return (
        prediction,
        reasons,
        diet,
        avoid,
        exercise,
        advice
    )


# ============================================================
# HEART RESULT
# ============================================================

def heart_result(
    features,
    prediction_value,
    positive,
    negative
):

    reasons = []

    if prediction_value == 1:

        prediction = positive

        add_reason(
            reasons,
            "📊",
            "The model identified a feature pattern associated with increased cardiovascular risk."
        )

        if features[0] >= 55:

            add_reason(
                reasons,
                "👤",
                "Age is an important cardiovascular risk factor."
            )

        if features[3] >= 140:

            add_reason(
                reasons,
                "🩸",
                "The resting blood pressure value is elevated."
            )

        if features[4] >= 240:

            add_reason(
                reasons,
                "🧪",
                "The cholesterol value is in a high range."
            )

        if features[7] < 100:

            add_reason(
                reasons,
                "❤️",
                "The maximum heart rate value is relatively low."
            )

        if features[9] > 2:

            add_reason(
                reasons,
                "📈",
                "The ST depression value is elevated."
            )

        if int(features[8]) == 1:

            add_reason(
                reasons,
                "🏃",
                "Exercise-induced angina was indicated."
            )

        if int(features[11]) > 0:

            add_reason(
                reasons,
                "🫀",
                "The CA feature has a non-zero value."
            )

    else:

        prediction = negative

        reasons = [

            {
                "emoji": "✅",
                "text":
                    "The model did not classify the submitted feature pattern as heart disease."
            },

            {
                "emoji": "📊",
                "text":
                    "The submitted features resulted in a negative model classification."
            }

        ]

    diet = [

        {
            "emoji": "🥬",
            "text":
                "Choose vegetables and leafy greens."
        },

        {
            "emoji": "🍎",
            "text":
                "Include fruits in balanced portions."
        },

        {
            "emoji": "🌾",
            "text":
                "Choose whole grains and fibre-rich foods."
        },

        {
            "emoji": "🐟",
            "text":
                "Choose fish and lean protein sources."
        }

    ]

    avoid = [

        {
            "emoji": "🍔",
            "text":
                "Reduce fast food and fried foods."
        },

        {
            "emoji": "🥓",
            "text":
                "Limit processed and high-fat meats."
        },

        {
            "emoji": "🧂",
            "text":
                "Limit excessive sodium intake."
        }

    ]

    exercise = [

        {
            "emoji": "🚶",
            "text":
                "Walking at a comfortable pace when medically appropriate."
        },

        {
            "emoji": "🚴",
            "text":
                "Suitable aerobic activity when appropriate."
        }

    ]

    advice = (
        "This result is not a medical diagnosis. "
        "Please consult a qualified healthcare professional "
        "for appropriate evaluation."
    )

    return (
        prediction,
        reasons,
        diet,
        avoid,
        exercise,
        advice
    )


# ============================================================
# CANCER RESULT
# ============================================================

def cancer_result(
    prediction_value,
    positive,
    negative
):

    if prediction_value == 1:

        prediction = positive

        reasons = [

            {
                "emoji": "🔬",
                "text":
                    "The model classified the submitted tumour feature pattern as malignant."
            },

            {
                "emoji": "📏",
                "text":
                    "Tumour measurement features contributed to the prediction."
            },

            {
                "emoji": "📊",
                "text":
                    "The model evaluates combinations of tumour measurements."
            }

        ]

    else:

        prediction = negative

        reasons = [

            {
                "emoji": "✅",
                "text":
                    "The model classified the submitted tumour feature pattern as benign."
            },

            {
                "emoji": "🔬",
                "text":
                    "The analysed measurements did not produce the malignant classification."
            },

            {
                "emoji": "📊",
                "text":
                    "The combined tumour measurements resulted in a benign model prediction."
            }

        ]

    diet = [

        {
            "emoji": "🥦",
            "text":
                "Eat a variety of vegetables."
        },

        {
            "emoji": "🍊",
            "text":
                "Include fruits as part of a balanced diet."
        },

        {
            "emoji": "🌾",
            "text":
                "Choose whole grains and fibre-rich foods."
        }

    ]

    avoid = [

        {
            "emoji": "🍟",
            "text":
                "Limit highly processed foods."
        },

        {
            "emoji": "🥤",
            "text":
                "Limit sugar-sweetened beverages."
        }

    ]

    exercise = [

        {
            "emoji": "🚶",
            "text":
                "Walking or suitable activity when medically appropriate."
        },

        {
            "emoji": "🧘",
            "text":
                "Gentle stretching or yoga when appropriate."
        }

    ]

    advice = (
        "A machine learning prediction is not a confirmed cancer diagnosis. "
        "Please consult a qualified doctor or specialist for appropriate evaluation."
    )

    return (
        prediction,
        reasons,
        diet,
        avoid,
        exercise,
        advice
    )


# ============================================================
# MAIN PREDICTION FUNCTION
# ============================================================

def predict_page(
    template,
    model,
    scaler,
    disease,
    positive,
    negative
):

    # --------------------------------------------------------
    # LOGIN CHECK
    # --------------------------------------------------------

    if not login_required():

        flash(
            "Please login to continue.",
            "warning"
        )

        return redirect(
            url_for("login")
        )

    # --------------------------------------------------------
    # GET PAGE
    # --------------------------------------------------------

    if request.method == "GET":

        return render_template(
            template
        )

    try:

        if model is None:

            flash(
                f"{disease} model is not available.",
                "danger"
            )

            return render_template(
                template
            )

        values = request.form

        # ====================================================
        # DIABETES
        # ====================================================

        if disease == "Diabetes":

            features = [

                get_float(
                    values,
                    "pregnancies"
                ),

                get_float(
                    values,
                    "glucose"
                ),

                get_float(
                    values,
                    "bloodpressure"
                ),

                get_float(
                    values,
                    "skinthickness"
                ),

                get_float(
                    values,
                    "insulin"
                ),

                get_float(
                    values,
                    "bmi"
                ),

                get_float(
                    values,
                    "dpf"
                ),

                get_float(
                    values,
                    "age"
                )

            ]

            ranges = [

                (0, 20, "Pregnancies"),

                (1, 500, "Glucose"),

                (1, 250, "Blood pressure"),

                (0, 100, "Skin thickness"),

                (0, 1000, "Insulin"),

                (1, 100, "BMI"),

                (0, 5, "Diabetes pedigree function"),

                (1, 120, "Age")

            ]

            for i, (
                minimum,
                maximum,
                name
            ) in enumerate(ranges):

                validate_range(
                    features[i],
                    name,
                    minimum,
                    maximum
                )

            feature_names = DIABETES_FEATURES

        # ====================================================
        # HEART
        # ====================================================

        elif disease == "Heart Disease":

            features = [

                get_float(
                    values,
                    "age"
                ),

                get_float(
                    values,
                    "sex"
                ),

                get_float(
                    values,
                    "cp"
                ),

                get_float(
                    values,
                    "trestbps"
                ),

                get_float(
                    values,
                    "chol"
                ),

                get_float(
                    values,
                    "fbs"
                ),

                get_float(
                    values,
                    "restecg"
                ),

                get_float(
                    values,
                    "thalach"
                ),

                get_float(
                    values,
                    "exang"
                ),

                get_float(
                    values,
                    "oldpeak"
                ),

                get_float(
                    values,
                    "slope"
                ),

                get_float(
                    values,
                    "ca"
                ),

                get_float(
                    values,
                    "thal"
                )

            ]

            ranges = [

                (1, 120, "Age"),

                (0, 1, "Sex"),

                (0, 3, "Chest pain"),

                (50, 250, "Resting blood pressure"),

                (50, 700, "Cholesterol"),

                (0, 1, "Fasting blood sugar"),

                (0, 2, "Resting ECG"),

                (50, 250, "Maximum heart rate"),

                (0, 1, "Exercise angina"),

                (0, 10, "ST depression"),

                (0, 2, "Slope"),

                (0, 4, "CA"),

                (0, 3, "Thal")

            ]

            for i, (
                minimum,
                maximum,
                name
            ) in enumerate(ranges):

                validate_range(
                    features[i],
                    name,
                    minimum,
                    maximum
                )

            feature_names = HEART_FEATURES

        # ====================================================
        # BREAST CANCER
        # ====================================================

        elif disease == "Breast Cancer":

            features = []

            for field in CANCER_FORM_FEATURES:

                features.append(
                    get_float(
                        values,
                        field
                    )
                )

            if len(features) != 30:

                raise ValueError(
                    "Breast cancer requires 30 features."
                )

            feature_names = CANCER_FEATURES

        else:

            raise ValueError(
                "Unknown disease."
            )

        # ====================================================
        # INPUT DATA
        # ====================================================

        input_data = np.asarray(
            [features],
            dtype=float
        )

        # ====================================================
        # SCALING
        # ====================================================

        if scaler is not None:

            test_data = scaler.transform(
                input_data
            )

        else:

            test_data = input_data

        # ====================================================
        # PREDICTION
        # ====================================================

        raw_prediction = model.predict(
            test_data
        )[0]

        prediction_value = int(
            raw_prediction
        )

        if prediction_value not in [0, 1]:

            raise ValueError(
                "Unexpected model output."
            )

        # ====================================================
        # RISK
        # ====================================================

        risk = calculate_risk(
            model,
            test_data
        )

        # ====================================================
        # RESULT DETAILS
        # ====================================================

        if disease == "Diabetes":

            (
                prediction,
                reasons,
                diet,
                avoid,
                exercise,
                advice
            ) = diabetes_result(
                features,
                prediction_value,
                positive,
                negative
            )

        elif disease == "Heart Disease":

            (
                prediction,
                reasons,
                diet,
                avoid,
                exercise,
                advice
            ) = heart_result(
                features,
                prediction_value,
                positive,
                negative
            )

        else:

            (
                prediction,
                reasons,
                diet,
                avoid,
                exercise,
                advice
            ) = cancer_result(
                prediction_value,
                positive,
                negative
            )

        # ====================================================
        # SHAP
        # ====================================================

        shap_data = create_shap_explanation(

            model=model,

            scaler=scaler,

            features=features,

            feature_names=feature_names,

            disease=disease

        )

        # ====================================================
        # LIME
        # ====================================================

        lime_data = create_lime_explanation(

            model=model,

            scaler=scaler,

            features=features,

            feature_names=feature_names,

            disease=disease

        )

        # ====================================================
        # COUNTERFACTUAL
        # IMPORTANT:
        # This MUST be inside predict_page()
        # ====================================================

        counterfactual_data = (
            create_counterfactual_explanation(

                model=model,

                scaler=scaler,

                features=features,

                feature_names=feature_names,

                disease=disease

            )
        )

        # ====================================================
        # SAVE PREDICTION
        # ====================================================

        saved = save_prediction(

            disease=disease,

            prediction=prediction,

            risk=risk

        )

        if not saved:

            print(
                "WARNING: Prediction was not saved."
            )

        # ====================================================
        # TRANSLATE RESULT FOR DISPLAY
        # ====================================================

        prediction = translate_result_content(prediction)
        reasons = translate_result_content(reasons)
        diet = translate_result_content(diet)
        avoid = translate_result_content(avoid)
        exercise = translate_result_content(exercise)
        advice = translate_result_content(advice)
        counterfactual_data = translate_result_content(
            counterfactual_data
        )

        # ====================================================
        # RESULT PAGE
        # ====================================================

        return render_template(

            "result.html",

            disease=disease,

            prediction=prediction,

            prediction_value=prediction_value,

            risk=risk,

            reasons=reasons,

            diet=diet,

            avoid=avoid,

            exercise=exercise,

            advice=advice,

            shap_data=shap_data,

            lime_data=lime_data,

            counterfactual_data=counterfactual_data

        )

    except ValueError as error:

        print(
            "VALIDATION ERROR:",
            repr(error)
        )

        flash(
            str(error),
            "danger"
        )

        return render_template(
            template
        )

    except Exception as error:

        print(
            "PREDICTION ERROR:",
            repr(error)
        )

        flash(
            "Unable to generate prediction. "
            "Please check the input values and model files.",
            "danger"
        )

        return render_template(
            template
        )


# ============================================================
# DIABETES ROUTE
# ============================================================

@app.route(
    "/diabetes",
    methods=["GET", "POST"]
)
def diabetes():

    language = session.get(
        "language",
        "English"
    )

    t = TRANSLATIONS.get(
        language,
        TRANSLATIONS["English"]
    )

    return predict_page(

        template="diabetes.html",

        model=diabetes_model,

        scaler=diabetes_scaler,

        disease="Diabetes",

        positive="Diabetic",

        negative="Not Diabetic"

    )


# ============================================================
# HEART ROUTE
# ============================================================

@app.route(
    "/heart",
    methods=["GET", "POST"]
)
def heart():

    language = session.get(
        "language",
        "English"
    )

    t = TRANSLATIONS.get(
        language,
        TRANSLATIONS["English"]
    )

    return predict_page(

        template="heart.html",

        model=heart_model,

        scaler=heart_scaler,

        disease="Heart Disease",

        positive="Heart Disease Detected",

        negative="Healthy"

    )


# ============================================================
# CANCER ROUTE
# ============================================================

@app.route(
    "/cancer",
    methods=["GET", "POST"]
)
def cancer():

    language = session.get(
        "language",
        "English"
    )

    t = TRANSLATIONS.get(
        language,
        TRANSLATIONS["English"]
    )

    return predict_page(

        template="cancer.html",

        model=cancer_model,

        scaler=cancer_scaler,

        disease="Breast Cancer",

        positive="Malignant",

        negative="Benign"

    )


# ============================================================
# PREDICTION HISTORY
# ============================================================

@app.route("/history")
def history():

    if not login_required():

        flash(
            "Please login to continue.",
            "warning"
        )

        return redirect(
            url_for("login")
        )

    connection = None

    try:

        connection = get_db()

        user = connection.execute(
            """
            SELECT
                id,
                name,
                email,
                created_at
            FROM users
            WHERE id = ?
            """,
            (
                session["user_id"],
            )
        ).fetchone()

        if user is None:

            session.clear()

            flash(
                "User account not found.",
                "warning"
            )

            return redirect(
                url_for("login")
            )

        rows = connection.execute(
            """
            SELECT
                id,
                disease,
                prediction,
                risk,
                created_at
            FROM predictions
            WHERE user_id = ?
            ORDER BY id DESC
            """,
            (
                session["user_id"],
            )
        ).fetchall()

        # Keep raw English values for filtering/database logic and
        # also prepare translated values for the template.
        predictions = []

        for row in rows:

            item = dict(row)

            if item["disease"] == "Diabetes":
                item["display_disease"] = RESULT_TRANSLATIONS[
                    session.get("language", "English")
                ]["diabetes"]
            elif item["disease"] == "Heart Disease":
                item["display_disease"] = RESULT_TRANSLATIONS[
                    session.get("language", "English")
                ]["heart_disease"]
            elif item["disease"] == "Breast Cancer":
                item["display_disease"] = RESULT_TRANSLATIONS[
                    session.get("language", "English")
                ]["breast_cancer"]
            else:
                item["display_disease"] = item["disease"]

            prediction_translation = {
                "Diabetic": "diabetic",
                "Not Diabetic": "not_diabetic",
                "Heart Disease Detected": "heart_disease_detected",
                "Healthy": "healthy",
                "Malignant": "malignant",
                "Benign": "benign"
            }

            prediction_key = prediction_translation.get(
                item["prediction"]
            )

            if prediction_key:
                item["display_prediction"] = RESULT_TRANSLATIONS[
                    session.get("language", "English")
                ][prediction_key]
            else:
                item["display_prediction"] = item["prediction"]

            predictions.append(item)

        diabetes_count = 0

        heart_count = 0

        cancer_count = 0

        for row in predictions:

            disease_name = str(
                row["disease"] or ""
            ).lower()

            if "diabetes" in disease_name:

                diabetes_count += 1

            elif "heart" in disease_name:

                heart_count += 1

            elif "cancer" in disease_name:

                cancer_count += 1

        total_predictions = len(
            predictions
        )

        return render_template(

            "history.html",

            user=user,

            predictions=predictions,

            total_predictions=
                total_predictions,

            diabetes_count=
                diabetes_count,

            heart_count=
                heart_count,

            cancer_count=
                cancer_count,

            current_language=session.get(
                "language",
                "English"
            )

        )

    except sqlite3.Error as error:

        print(
            "HISTORY DATABASE ERROR:",
            repr(error)
        )

        return (
            "History database error: " +
            str(error),
            500
        )

    except Exception as error:

        print(
            "HISTORY ERROR:",
            repr(error)
        )

        return (
            "History error: " +
            str(error),
            500
        )

    finally:

        if connection is not None:

            connection.close()


# ============================================================
# RISK HISTORY DATA
# ============================================================

@app.route(
    "/risk-history-data"
)
def risk_history_data():

    if not login_required():

        return jsonify({
            "error":
                "Login required"
        }), 401

    connection = get_db()

    try:

        rows = connection.execute(
            """
            SELECT
                disease,
                risk,
                created_at
            FROM predictions
            WHERE user_id = ?
            AND risk IS NOT NULL
            ORDER BY id ASC
            """,
            (
                session["user_id"],
            )
        ).fetchall()

        result = []

        for row in rows:

            result.append({

                "disease":
                    row["disease"],

                "risk":
                    float(
                        row["risk"]
                        or 0
                    ),

                "date":
                    row["created_at"]

            })

        return jsonify(
            result
        )

    except sqlite3.Error as error:

        print(
            "RISK HISTORY ERROR:",
            repr(error)
        )

        return jsonify([])

    finally:

        connection.close()


# ============================================================
# RISK HISTORY BY DISEASE
# ============================================================

@app.route(
    "/risk-history/<path:disease>"
)
def risk_history_disease(disease):

    if not login_required():

        return jsonify({
            "error":
                "Login required"
        }), 401

    allowed_diseases = [

        "Diabetes",

        "Heart Disease",

        "Breast Cancer"

    ]

    if disease not in allowed_diseases:

        return jsonify({
            "error":
                "Invalid disease"
        }), 400

    connection = get_db()

    try:

        rows = connection.execute(
            """
            SELECT
                risk,
                created_at
            FROM predictions
            WHERE user_id = ?
            AND disease = ?
            AND risk IS NOT NULL
            ORDER BY id ASC
            """,
            (
                session["user_id"],
                disease
            )
        ).fetchall()

        result = []

        for row in rows:

            result.append({

                "risk":
                    float(
                        row["risk"]
                        or 0
                    ),

                "date":
                    row["created_at"]

            })

        return jsonify(
            result
        )

    except sqlite3.Error as error:

        print(
            "DISEASE RISK HISTORY ERROR:",
            repr(error)
        )

        return jsonify([])

    finally:

        connection.close()


# ============================================================
# STATISTICS
# ============================================================

@app.route("/statistics")
def statistics():

    if not login_required():

        flash(
            "Please login to continue.",
            "warning"
        )

        return redirect(
            url_for("login")
        )

    connection = get_db()

    try:

        total_users = connection.execute(
            """
            SELECT COUNT(*) AS count
            FROM users
            """
        ).fetchone()["count"]

        total_predictions = connection.execute(
            """
            SELECT COUNT(*) AS count
            FROM predictions
            """
        ).fetchone()["count"]

        diabetes_count = connection.execute(
            """
            SELECT COUNT(*) AS count
            FROM predictions
            WHERE disease = 'Diabetes'
            """
        ).fetchone()["count"]

        heart_count = connection.execute(
            """
            SELECT COUNT(*) AS count
            FROM predictions
            WHERE disease = 'Heart Disease'
            """
        ).fetchone()["count"]

        cancer_count = connection.execute(
            """
            SELECT COUNT(*) AS count
            FROM predictions
            WHERE disease = 'Breast Cancer'
            """
        ).fetchone()["count"]

        if total_predictions > 0:

            diabetes_percentage = round(
                diabetes_count /
                total_predictions *
                100,
                1
            )

            heart_percentage = round(
                heart_count /
                total_predictions *
                100,
                1
            )

            cancer_percentage = round(
                cancer_count /
                total_predictions *
                100,
                1
            )

        else:

            diabetes_percentage = 0

            heart_percentage = 0

            cancer_percentage = 0

        return render_template(

            "statistics.html",

            total_users=
                total_users,

            total_predictions=
                total_predictions,

            diabetes_count=
                diabetes_count,

            heart_count=
                heart_count,

            cancer_count=
                cancer_count,

            diabetes_percentage=
                diabetes_percentage,

            heart_percentage=
                heart_percentage,

            cancer_percentage=
                cancer_percentage

        )

    except sqlite3.Error as error:

        print(
            "STATISTICS ERROR:",
            repr(error)
        )

        return (
            "Statistics database error: " +
            str(error),
            500
        )

    finally:

        connection.close()


# ============================================================
# LOGOUT
# ============================================================

@app.route("/logout")
def logout():

    session.clear()

    flash(
        "You have successfully logged out.",
        "success"
    )

    return redirect(
        url_for("login")
    )


# ============================================================
# ERROR HANDLERS
# ============================================================

@app.errorhandler(404)
def page_not_found(error):

    try:

        return render_template(
            "404.html"
        ), 404

    except Exception:

        return (
            "Page not found.",
            404
        )


@app.errorhandler(500)
def internal_server_error(error):

    try:

        return render_template(
            "500.html"
        ), 500

    except Exception:

        return (
            "Internal server error.",
            500
        )


# ============================================================
# START APPLICATION
# ============================================================

if __name__ == "__main__":

    print()
    print("=" * 70)
    print("MULTI DISEASE PREDICTION SYSTEM")
    print("=" * 70)

    print(
        "Database:",
        DATABASE
    )

    print(
        "Model Directory:",
        MODEL_DIR
    )

    print(
        "Explanation Directory:",
        EXPLANATION_DIR
    )

    print()

    print(
        "Diabetes Model:",
        "Loaded"
        if diabetes_model is not None
        else "NOT FOUND"
    )

    print(
        "Heart Model:",
        "Loaded"
        if heart_model is not None
        else "NOT FOUND"
    )

    print(
        "Cancer Model:",
        "Loaded"
        if cancer_model is not None
        else "NOT FOUND"
    )

    print("=" * 70)

    print(
        "Server: http://127.0.0.1:5000"
    )

    print("=" * 70)

    print()

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )