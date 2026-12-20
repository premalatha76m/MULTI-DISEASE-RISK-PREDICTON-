# ============================================================
# MULTI DISEASE PREDICTION SYSTEM
# translations.py
#
# Supported Languages:
#   English
#   Tamil
#
# IMPORTANT:
# Keep translation keys IDENTICAL in both languages.
# ============================================================


TRANSLATIONS = {

    # ========================================================
    # ENGLISH
    # ========================================================

    "English": {

        # ----------------------------------------------------
        # COMMON
        # ----------------------------------------------------

        "app_name": "Multi Disease Prediction System",
        "app_short": "Intelligent Health Analytics",

        "dashboard": "Dashboard",
        "history": "Prediction History",
        "statistics": "Statistics",
        "profile": "Profile",
        "settings": "Settings",
        "logout": "Logout",

        "back_dashboard": "Back to Dashboard",
        "back_to_dashboard": "Back to Dashboard",

        "select_language": "Select Language",
        "english": "English",
        "tamil": "தமிழ்",

        "submit": "Submit",
        "predict": "Predict",
        "prediction": "Prediction",

        "required": "Required",
        "optional": "Optional",
        "reset": "Reset",

        "yes": "Yes",
        "no": "No",

        "analyzing": "Analyzing...",
        "loading": "Loading...",

        "error": "Error",
        "success": "Success",

        # ----------------------------------------------------
        # DISEASES
        # ----------------------------------------------------

        "diabetes": "Diabetes",
        "heart_disease": "Heart Disease",
        "breast_cancer": "Breast Cancer",

        # ----------------------------------------------------
        # DASHBOARD
        # ----------------------------------------------------

        "welcome": "Welcome",

        "dashboard_description":
            "Your intelligent health prediction dashboard.",

        "select_module":
            "Select a prediction module below to continue.",

        "disease_prediction_modules":
            "Disease Prediction Modules",

        "module_description":
            "Choose a module and enter the required medical information for prediction.",

        "diabetes_description":
            "Assess diabetes risk using important clinical measurements.",

        "heart_description":
            "Assess cardiovascular risk using clinical heart-health parameters.",

        "cancer_description":
            "Analyse breast tumour measurements using a machine learning model.",

        "start_prediction":
            "Start Prediction",

        # ----------------------------------------------------
        # DIABETES FORM
        # ----------------------------------------------------

        "diabetes_prediction":
            "Diabetes Prediction",

        "diabetes_subtitle":
            "Enter the required health information to assess diabetes risk.",

        "patient_information":
            "Patient Information",

        "blood_metabolic_information":
            "Blood & Metabolic Information",

        "bmi_diabetes_risk_information":
            "BMI & Diabetes Risk Information",

        "patient_health_information":
            "Patient Health Information",

        "accurate_information":
            "Please enter accurate information for better prediction results.",

        # ----------------------------------------------------
        # DIABETES FIELDS
        # ----------------------------------------------------

        "pregnancies":
            "Pregnancies",

        "pregnancies_help":
            "Number of pregnancies",

        "number_of_pregnancies":
            "Number of pregnancies",

        "glucose":
            "Glucose",

        "glucose_level":
            "Glucose Level",

        "glucose_help":
            "Plasma glucose concentration",

        "plasma_glucose":
            "Plasma glucose concentration",

        "blood_pressure":
            "Blood Pressure",

        "blood_pressure_help":
            "Diastolic blood pressure in mm Hg",

        "diastolic_bp":
            "Diastolic blood pressure in mm Hg",

        "skin_thickness":
            "Skin Thickness",

        "skin_thickness_help":
            "Triceps skin fold thickness in mm",

        "skin_fold":
            "Triceps skin fold thickness in mm",

        "insulin":
            "Insulin",

        "insulin_help":
            "Serum insulin level",

        "serum_insulin":
            "Serum insulin level",

        "bmi":
            "BMI",

        "body_mass_index":
            "Body Mass Index (BMI)",

        "bmi_help":
            "Body Mass Index",

        "bmi_value":
            "Body Mass Index value",

        "dpf":
            "Diabetes Pedigree Function",

        "dpf_help":
            "Diabetes hereditary risk indicator",

        "diabetes_pedigree_function":
            "Diabetes Pedigree Function",

        "hereditary_risk":
            "Diabetes hereditary risk indicator",

        "age":
            "Age",

        "age_help":
            "Age in years",

        "age_years":
            "Age in years",

        "predict_diabetes":
            "Predict Diabetes",

        # ----------------------------------------------------
        # DIABETES JAVASCRIPT VALIDATION
        # ----------------------------------------------------

        "field_required":
            "This field is required.",

        "pregnancies_range":
            "Pregnancies must be between 0 and 17.",

        "glucose_range":
            "Glucose must be between 1 and 400.",

        "blood_pressure_range":
            "Blood pressure must be between 1 and 250.",

        "skin_thickness_range":
            "Skin thickness must be between 0 and 150 mm.",

        "insulin_range":
            "Insulin must be between 0 and 900.",

        "bmi_range":
            "BMI must be between 1 and 80.",

        "dpf_range":
            "DPF must be between 0 and 3.",

        "age_range":
            "Age must be between 1 and 120.",

        # ----------------------------------------------------
        # INFORMATION / DISCLAIMER
        # ----------------------------------------------------

        "important":
            "Important:",

        "educational_prediction":
            "This system provides a machine-learning prediction for educational and informational purposes. "
            "It is not a medical diagnosis. Please consult a qualified healthcare professional for medical decisions.",

        "disclaimer":
            "This result is generated by a machine learning model and is not a medical diagnosis.",

        "consult_doctor":
            "Please consult a qualified healthcare professional for proper medical evaluation.",

        # ----------------------------------------------------
        # HEART FORM
        # ----------------------------------------------------

        "heart_prediction":
            "Heart Disease Prediction",

        "heart_subtitle":
            "Enter the required cardiovascular information for prediction.",

        "sex":
            "Sex",

        "sex_help":
            "Biological sex used by the trained model",

        "chest_pain":
            "Chest Pain Type",

        "chest_pain_help":
            "Chest pain category",

        "resting_bp":
            "Resting Blood Pressure",

        "resting_bp_help":
            "Resting blood pressure in mm Hg",

        "cholesterol":
            "Cholesterol",

        "cholesterol_help":
            "Serum cholesterol level",

        "fasting_blood_sugar":
            "Fasting Blood Sugar",

        "fasting_blood_sugar_help":
            "Fasting blood sugar indicator",

        "resting_ecg":
            "Resting ECG",

        "resting_ecg_help":
            "Resting electrocardiographic result",

        "max_heart_rate":
            "Maximum Heart Rate",

        "max_heart_rate_help":
            "Maximum heart rate achieved",

        "exercise_angina":
            "Exercise Angina",

        "exercise_angina_help":
            "Exercise-induced angina indicator",

        "st_depression":
            "ST Depression",

        "st_depression_help":
            "ST depression induced by exercise",

        "slope":
            "Slope",

        "slope_help":
            "Slope of the peak exercise ST segment",

        "ca":
            "CA",

        "ca_help":
            "Number of major vessels",

        "thal":
            "Thal",

        "thal_help":
            "Thalassemia-related model feature",

        "predict_heart":
            "Predict Heart Disease",

        # ----------------------------------------------------
        # CANCER FORM
        # ----------------------------------------------------

        "cancer_prediction":
            "Breast Cancer Prediction",

        "cancer_subtitle":
            "Enter tumour measurement values for machine learning analysis.",

        "radius_mean":
            "Radius Mean",

        "texture_mean":
            "Texture Mean",

        "perimeter_mean":
            "Perimeter Mean",

        "area_mean":
            "Area Mean",

        "smoothness_mean":
            "Smoothness Mean",

        "compactness_mean":
            "Compactness Mean",

        "concavity_mean":
            "Concavity Mean",

        "concave_points_mean":
            "Concave Points Mean",

        "symmetry_mean":
            "Symmetry Mean",

        "fractal_dimension_mean":
            "Fractal Dimension Mean",

        "radius_se":
            "Radius SE",

        "texture_se":
            "Texture SE",

        "perimeter_se":
            "Perimeter SE",

        "area_se":
            "Area SE",

        "smoothness_se":
            "Smoothness SE",

        "compactness_se":
            "Compactness SE",

        "concavity_se":
            "Concavity SE",

        "concave_points_se":
            "Concave Points SE",

        "symmetry_se":
            "Symmetry SE",

        "fractal_dimension_se":
            "Fractal Dimension SE",

        "radius_worst":
            "Radius Worst",

        "texture_worst":
            "Texture Worst",

        "perimeter_worst":
            "Perimeter Worst",

        "area_worst":
            "Area Worst",

        "smoothness_worst":
            "Smoothness Worst",

        "compactness_worst":
            "Compactness Worst",

        "concavity_worst":
            "Concavity Worst",

        "concave_points_worst":
            "Concave Points Worst",

        "symmetry_worst":
            "Symmetry Worst",

        "fractal_dimension_worst":
            "Fractal Dimension Worst",

        "predict_cancer":
            "Predict Breast Cancer",

        # ----------------------------------------------------
        # RESULT
        # ----------------------------------------------------

        "prediction_result":
            "Prediction Result",

        "risk_percentage":
            "Risk Percentage",

        "model_prediction":
            "Model Prediction",

        "positive_result":
            "Positive Prediction",

        "negative_result":
            "Negative Prediction",

        "reasons":
            "Reasons for Prediction",

        "recommended_diet":
            "Recommended Diet",

        "foods_to_avoid":
            "Foods to Avoid",

        "exercise":
            "Exercise Suggestions",

        "medical_advice":
            "Medical Advice",

        "no_risk_probability":
            "Risk probability is not available for this model.",

        "back_prediction":
            "Back to Prediction",

        # ----------------------------------------------------
        # HISTORY / PROFILE
        # ----------------------------------------------------

        "prediction_history":
            "Prediction History",

        "patient_profile":
            "Patient Profile",

        "name":
            "Name",

        "email":
            "Email",

        "member_since":
            "Member Since",

        "total_predictions":
            "Total Predictions",

        "date":
            "Date",

        "disease":
            "Disease",

        "risk":
            "Risk",

        "records":
            "Records",

        "no_prediction_history":
            "No Prediction History",

        "start_a_prediction":
            "Start a Prediction",

        # ----------------------------------------------------
        # STATISTICS
        # ----------------------------------------------------

        "system_analytics":
            "System Analytics",

        "prediction_statistics":
            "Prediction Statistics",

        "statistics_description":
            "Monitor registered users and analyse disease prediction activity performed through the Multi Disease Prediction System.",

        "total_registered_users":
            "Total Registered Users",

        "registered_users_description":
            "Total number of users registered in the application.",

        "disease_prediction_activity":
            "Disease-wise Prediction Activity",

        "predictions":
            "Predictions",

        "percent_of_predictions":
            "% of all predictions",

        "about_statistics":
            "About System Statistics",

        "statistics_information":
            "These statistics are generated automatically from data stored in the application's SQLite database.",

        "registered_users_info":
            "Registered users are calculated from the users table.",

        "prediction_records_info":
            "Total predictions are calculated from the predictions table.",

        "diabetes_records_info":
            "Diabetes prediction records are counted separately.",

        "heart_records_info":
            "Heart disease prediction records are counted separately.",

        "cancer_records_info":
            "Breast cancer prediction records are counted separately.",

        "authentication_info":
            "User authentication is protected using password hashing.",

        # ----------------------------------------------------
        # FOOTER
        # ----------------------------------------------------

        "footer_ml":
            "Machine Learning Based Health Risk Assessment",

        "developed_using":
            "Developed using Flask, SQLite and Machine Learning"
    },


    # ========================================================
    # TAMIL
    # ========================================================

    "Tamil": {

        # ----------------------------------------------------
        # COMMON
        # ----------------------------------------------------

        "app_name":
            "பல நோய் கணிப்பு அமைப்பு",

        "app_short":
            "நுண்ணறிவு சுகாதார பகுப்பாய்வு",

        "dashboard":
            "முகப்பு பலகை",

        "history":
            "கணிப்பு வரலாறு",

        "statistics":
            "புள்ளிவிவரங்கள்",

        "profile":
            "சுயவிவரம்",

        "settings":
            "அமைப்புகள்",

        "logout":
            "வெளியேறு",

        "back_dashboard":
            "முகப்பு பலகைக்குத் திரும்பு",

        "back_to_dashboard":
            "முகப்பு பலகைக்குத் திரும்பு",

        "select_language":
            "மொழியைத் தேர்ந்தெடுக்கவும்",

        "english":
            "English",

        "tamil":
            "தமிழ்",

        "submit":
            "சமர்ப்பிக்கவும்",

        "predict":
            "கணிக்கவும்",

        "prediction":
            "கணிப்பு",

        "required":
            "கட்டாயம்",

        "optional":
            "விருப்பம்",

        "reset":
            "மீட்டமை",

        "yes":
            "ஆம்",

        "no":
            "இல்லை",

        "analyzing":
            "பகுப்பாய்வு செய்யப்படுகிறது...",

        "loading":
            "ஏற்றப்படுகிறது...",

        "error":
            "பிழை",

        "success":
            "வெற்றி",

        # ----------------------------------------------------
        # DISEASES
        # ----------------------------------------------------

        "diabetes":
            "நீரிழிவு நோய்",

        "heart_disease":
            "இதய நோய்",

        "breast_cancer":
            "மார்பகப் புற்றுநோய்",

        # ----------------------------------------------------
        # DASHBOARD
        # ----------------------------------------------------

        "welcome":
            "வரவேற்கிறோம்",

        "dashboard_description":
            "உங்கள் நுண்ணறிவு சுகாதார கணிப்பு முகப்பு பலகை.",

        "select_module":
            "தொடர கீழே உள்ள கணிப்பு தொகுதியைத் தேர்ந்தெடுக்கவும்.",

        "disease_prediction_modules":
            "நோய் கணிப்பு தொகுதிகள்",

        "module_description":
            "ஒரு தொகுதியைத் தேர்ந்தெடுத்து தேவையான மருத்துவ தகவல்களை உள்ளிடவும்.",

        "diabetes_description":
            "முக்கியமான மருத்துவ அளவீடுகளைப் பயன்படுத்தி நீரிழிவு அபாயத்தை மதிப்பிடவும்.",

        "heart_description":
            "மருத்துவ இதய அளவுருக்களைப் பயன்படுத்தி இதய நோய் அபாயத்தை மதிப்பிடவும்.",

        "cancer_description":
            "இயந்திரக் கற்றல் மாதிரியைப் பயன்படுத்தி மார்பகக் கட்டி அளவீடுகளை பகுப்பாய்வு செய்யவும்.",

        "start_prediction":
            "கணிப்பைத் தொடங்கவும்",

        # ----------------------------------------------------
        # DIABETES FORM
        # ----------------------------------------------------

        "diabetes_prediction":
            "நீரிழிவு நோய் கணிப்பு",

        "diabetes_subtitle":
            "நீரிழிவு அபாயத்தை மதிப்பிட தேவையான சுகாதார தகவல்களை உள்ளிடவும்.",

        "patient_information":
            "நோயாளி தகவல்",

        "blood_metabolic_information":
            "இரத்தம் மற்றும் வளர்சிதை மாற்ற தகவல்",

        "bmi_diabetes_risk_information":
            "BMI மற்றும் நீரிழிவு அபாய தகவல்",

        "patient_health_information":
            "நோயாளியின் சுகாதார தகவல்",

        "accurate_information":
            "சிறந்த கணிப்பு முடிவுகளுக்கு துல்லியமான தகவல்களை உள்ளிடவும்.",

        # ----------------------------------------------------
        # DIABETES FIELDS
        # ----------------------------------------------------

        "pregnancies":
            "கர்ப்பங்களின் எண்ணிக்கை",

        "pregnancies_help":
            "கர்ப்பங்களின் எண்ணிக்கை",

        "number_of_pregnancies":
            "கர்ப்பங்களின் எண்ணிக்கை",

        "glucose":
            "குளுக்கோஸ்",

        "glucose_level":
            "குளுக்கோஸ் அளவு",

        "glucose_help":
            "பிளாஸ்மா குளுக்கோஸ் செறிவு",

        "plasma_glucose":
            "பிளாஸ்மா குளுக்கோஸ் செறிவு",

        "blood_pressure":
            "இரத்த அழுத்தம்",

        "blood_pressure_help":
            "டயஸ்டாலிக் இரத்த அழுத்தம் mm Hg-ல்",

        "diastolic_bp":
            "டயஸ்டாலிக் இரத்த அழுத்தம் mm Hg-ல்",

        "skin_thickness":
            "தோல் தடிமன்",

        "skin_thickness_help":
            "டிரைசெப்ஸ் தோல் மடிப்பு தடிமன் mm-ல்",

        "skin_fold":
            "டிரைசெப்ஸ் தோல் மடிப்பு தடிமன் mm-ல்",

        "insulin":
            "இன்சுலின்",

        "insulin_help":
            "சீரம் இன்சுலின் அளவு",

        "serum_insulin":
            "சீரம் இன்சுலின் அளவு",

        "bmi":
            "BMI",

        "body_mass_index":
            "உடல் நிறை குறியீடு (BMI)",

        "bmi_help":
            "உடல் நிறை குறியீடு",

        "bmi_value":
            "உடல் நிறை குறியீட்டு மதிப்பு",

        "dpf":
            "நீரிழிவு மரபியல் செயல்பாடு",

        "dpf_help":
            "நீரிழிவு மரபியல் தொடர்பான அளவீடு",

        "diabetes_pedigree_function":
            "நீரிழிவு மரபியல் செயல்பாடு",

        "hereditary_risk":
            "நீரிழிவு பரம்பரை அபாயக் குறியீடு",

        "age":
            "வயது",

        "age_help":
            "வயது ஆண்டுகளில்",

        "age_years":
            "வயது ஆண்டுகளில்",

        "predict_diabetes":
            "நீரிழிவைக் கணிக்கவும்",

        # ----------------------------------------------------
        # DIABETES JAVASCRIPT VALIDATION
        # ----------------------------------------------------

        "field_required":
            "இந்த புலம் கட்டாயமாகும்.",

        "pregnancies_range":
            "கர்ப்பங்களின் எண்ணிக்கை 0 முதல் 17 வரை இருக்க வேண்டும்.",

        "glucose_range":
            "குளுக்கோஸ் 1 முதல் 400 வரை இருக்க வேண்டும்.",

        "blood_pressure_range":
            "இரத்த அழுத்தம் 1 முதல் 250 வரை இருக்க வேண்டும்.",

        "skin_thickness_range":
            "தோல் தடிமன் 0 முதல் 150 mm வரை இருக்க வேண்டும்.",

        "insulin_range":
            "இன்சுலின் 0 முதல் 900 வரை இருக்க வேண்டும்.",

        "bmi_range":
            "BMI 1 முதல் 80 வரை இருக்க வேண்டும்.",

        "dpf_range":
            "DPF 0 முதல் 3 வரை இருக்க வேண்டும்.",

        "age_range":
            "வயது 1 முதல் 120 வரை இருக்க வேண்டும்.",

        # ----------------------------------------------------
        # INFORMATION / DISCLAIMER
        # ----------------------------------------------------

        "important":
            "முக்கியம்:",

        "educational_prediction":
            "இந்த அமைப்பு கல்வி மற்றும் தகவல் நோக்கங்களுக்காக இயந்திரக் கற்றல் கணிப்பை வழங்குகிறது. "
            "இது மருத்துவ நோயறிதல் அல்ல. மருத்துவ முடிவுகளுக்கு தகுதியான சுகாதார நிபுணரை அணுகவும்.",

        "disclaimer":
            "இந்த முடிவு இயந்திரக் கற்றல் மாதிரியால் உருவாக்கப்பட்டது. இது மருத்துவ நோயறிதல் அல்ல.",

        "consult_doctor":
            "சரியான மருத்துவ மதிப்பீட்டிற்குத் தகுதியான சுகாதார நிபுணரை அணுகவும்.",

        # ----------------------------------------------------
        # HEART FORM
        # ----------------------------------------------------

        "heart_prediction":
            "இதய நோய் கணிப்பு",

        "heart_subtitle":
            "இதய நோய் கணிப்பிற்குத் தேவையான இருதய சுகாதார தகவல்களை உள்ளிடவும்.",

        "sex":
            "உயிரியல் பாலினம்",

        "sex_help":
            "பயிற்சி பெற்ற மாதிரியில் பயன்படுத்தப்படும் உயிரியல் பாலின மதிப்பு",

        "chest_pain":
            "மார்பு வலி வகை",

        "chest_pain_help":
            "மார்பு வலி வகை",

        "resting_bp":
            "ஓய்வு இரத்த அழுத்தம்",

        "resting_bp_help":
            "ஓய்வு நிலையில் உள்ள இரத்த அழுத்தம் mm Hg-ல்",

        "cholesterol":
            "கொலஸ்ட்ரால்",

        "cholesterol_help":
            "சீரம் கொலஸ்ட்ரால் அளவு",

        "fasting_blood_sugar":
            "வெறும் வயிற்று இரத்த சர்க்கரை",

        "fasting_blood_sugar_help":
            "வெறும் வயிற்று இரத்த சர்க்கரை குறியீடு",

        "resting_ecg":
            "ஓய்வு ECG",

        "resting_ecg_help":
            "ஓய்வு நிலையில் எடுக்கப்பட்ட ECG முடிவு",

        "max_heart_rate":
            "அதிகபட்ச இதயத் துடிப்பு",

        "max_heart_rate_help":
            "அடையப்பட்ட அதிகபட்ச இதயத் துடிப்பு",

        "exercise_angina":
            "உடற்பயிற்சி சார்ந்த ஆஞ்சினா",

        "exercise_angina_help":
            "உடற்பயிற்சியால் ஏற்படும் ஆஞ்சினா குறியீடு",

        "st_depression":
            "ST Depression",

        "st_depression_help":
            "உடற்பயிற்சியால் ஏற்படும் ST Depression",

        "slope":
            "சாய்வு",

        "slope_help":
            "உடற்பயிற்சியின் போது ST segment சாய்வு",

        "ca":
            "CA",

        "ca_help":
            "முக்கிய இரத்த நாளங்களின் எண்ணிக்கை",

        "thal":
            "Thal",

        "thal_help":
            "Thalassemia தொடர்பான மாதிரி அளவீடு",

        "predict_heart":
            "இதய நோயைக் கணிக்கவும்",

        # ----------------------------------------------------
        # CANCER FORM
        # ----------------------------------------------------

        "cancer_prediction":
            "மார்பகப் புற்றுநோய் கணிப்பு",

        "cancer_subtitle":
            "இயந்திரக் கற்றல் பகுப்பாய்விற்குத் தேவையான கட்டி அளவீடுகளை உள்ளிடவும்.",

        "radius_mean":
            "ஆரம் சராசரி",

        "texture_mean":
            "Texture சராசரி",

        "perimeter_mean":
            "சுற்றளவு சராசரி",

        "area_mean":
            "பரப்பளவு சராசரி",

        "smoothness_mean":
            "மென்மை சராசரி",

        "compactness_mean":
            "Compactness சராசரி",

        "concavity_mean":
            "உள்நோக்கு வளைவு சராசரி",

        "concave_points_mean":
            "உள்நோக்கு புள்ளிகள் சராசரி",

        "symmetry_mean":
            "சமச்சீர் சராசரி",

        "fractal_dimension_mean":
            "Fractal Dimension சராசரி",

        "radius_se":
            "ஆரம் SE",

        "texture_se":
            "Texture SE",

        "perimeter_se":
            "சுற்றளவு SE",

        "area_se":
            "பரப்பளவு SE",

        "smoothness_se":
            "மென்மை SE",

        "compactness_se":
            "Compactness SE",

        "concavity_se":
            "உள்நோக்கு வளைவு SE",

        "concave_points_se":
            "உள்நோக்கு புள்ளிகள் SE",

        "symmetry_se":
            "சமச்சீர் SE",

        "fractal_dimension_se":
            "Fractal Dimension SE",

        "radius_worst":
            "ஆரம் அதிகபட்ச மதிப்பு",

        "texture_worst":
            "Texture அதிகபட்ச மதிப்பு",

        "perimeter_worst":
            "சுற்றளவு அதிகபட்ச மதிப்பு",

        "area_worst":
            "பரப்பளவு அதிகபட்ச மதிப்பு",

        "smoothness_worst":
            "மென்மை அதிகபட்ச மதிப்பு",

        "compactness_worst":
            "Compactness அதிகபட்ச மதிப்பு",

        "concavity_worst":
            "உள்நோக்கு வளைவு அதிகபட்ச மதிப்பு",

        "concave_points_worst":
            "உள்நோக்கு புள்ளிகள் அதிகபட்ச மதிப்பு",

        "symmetry_worst":
            "சமச்சீர் அதிகபட்ச மதிப்பு",

        "fractal_dimension_worst":
            "Fractal Dimension அதிகபட்ச மதிப்பு",

        "predict_cancer":
            "மார்பகப் புற்றுநோயைக் கணிக்கவும்",

        # ----------------------------------------------------
        # RESULT
        # ----------------------------------------------------

        "prediction_result":
            "கணிப்பு முடிவு",

        "risk_percentage":
            "அபாய சதவீதம்",

        "model_prediction":
            "மாதிரி கணிப்பு",

        "positive_result":
            "நேர்மறை கணிப்பு",

        "negative_result":
            "எதிர்மறை கணிப்பு",

        "reasons":
            "கணிப்பிற்கான காரணங்கள்",

        "recommended_diet":
            "பரிந்துரைக்கப்படும் உணவு",

        "foods_to_avoid":
            "தவிர்க்க வேண்டிய உணவுகள்",

        "exercise":
            "உடற்பயிற்சி பரிந்துரைகள்",

        "medical_advice":
            "மருத்துவ ஆலோசனை",

        "no_risk_probability":
            "இந்த மாதிரிக்கான அபாய நிகழ்தகவு கிடைக்கவில்லை.",

        "back_prediction":
            "கணிப்பு பக்கத்திற்குத் திரும்பு",

        # ----------------------------------------------------
        # HISTORY / PROFILE
        # ----------------------------------------------------

        "prediction_history":
            "கணிப்பு வரலாறு",

        "patient_profile":
            "நோயாளர் சுயவிவரம்",

        "name":
            "பெயர்",

        "email":
            "மின்னஞ்சல்",

        "member_since":
            "உறுப்பினரான தேதி",

        "total_predictions":
            "மொத்த கணிப்புகள்",

        "date":
            "தேதி",

        "disease":
            "நோய்",

        "risk":
            "ஆபத்து",

        "records":
            "பதிவுகள்",

        "no_prediction_history":
            "கணிப்பு வரலாறு இல்லை",

        "start_a_prediction":
            "கணிப்பைத் தொடங்கவும்",

        # ----------------------------------------------------
        # STATISTICS
        # ----------------------------------------------------

        "system_analytics":
            "அமைப்பு பகுப்பாய்வு",

        "prediction_statistics":
            "கணிப்பு புள்ளிவிவரங்கள்",

        "statistics_description":
            "பதிவு செய்யப்பட்ட பயனர்கள் மற்றும் இந்த அமைப்பில் மேற்கொள்ளப்பட்ட நோய் கணிப்பு செயல்பாடுகளை கண்காணிக்கவும்.",

        "total_registered_users":
            "மொத்த பதிவு செய்யப்பட்ட பயனர்கள்",

        "registered_users_description":
            "பயன்பாட்டில் பதிவு செய்யப்பட்ட பயனர்களின் மொத்த எண்ணிக்கை.",

        "disease_prediction_activity":
            "நோய் வாரியான கணிப்பு செயல்பாடு",

        "predictions":
            "கணிப்புகள்",

        "percent_of_predictions":
            "மொத்த கணிப்புகளில் %",

        "about_statistics":
            "அமைப்பு புள்ளிவிவரங்கள் பற்றி",

        "statistics_information":
            "இந்த புள்ளிவிவரங்கள் SQLite தரவுத்தளத்தில் சேமிக்கப்பட்ட தரவிலிருந்து தானாக உருவாக்கப்படுகின்றன.",

        "registered_users_info":
            "பதிவு செய்யப்பட்ட பயனர்கள் users அட்டவணையிலிருந்து கணக்கிடப்படுகின்றனர்.",

        "prediction_records_info":
            "மொத்த கணிப்புகள் predictions அட்டவணையிலிருந்து கணக்கிடப்படுகின்றன.",

        "diabetes_records_info":
            "நீரிழிவு கணிப்பு பதிவுகள் தனியாக கணக்கிடப்படுகின்றன.",

        "heart_records_info":
            "இதய நோய் கணிப்பு பதிவுகள் தனியாக கணக்கிடப்படுகின்றன.",

        "cancer_records_info":
            "மார்பகப் புற்றுநோய் கணிப்பு பதிவுகள் தனியாக கணக்கிடப்படுகின்றன.",

        "authentication_info":
            "கடவுச்சொல் hashing மூலம் பயனர் அங்கீகாரம் பாதுகாக்கப்படுகிறது.",

        # ----------------------------------------------------
        # FOOTER
        # ----------------------------------------------------

        "footer_ml":
            "இயந்திரக் கற்றல் அடிப்படையிலான சுகாதார அபாய மதிப்பீடு",

        "developed_using":
            "Flask, SQLite மற்றும் Machine Learning பயன்படுத்தி உருவாக்கப்பட்டது"
    }
}


# ============================================================
# TRANSLATION VALIDATION
# ============================================================

english_keys = set(TRANSLATIONS["English"].keys())
tamil_keys = set(TRANSLATIONS["Tamil"].keys())

missing_in_tamil = english_keys - tamil_keys
missing_in_english = tamil_keys - english_keys


if missing_in_tamil:
    print("\nMissing keys in Tamil:")
    for key in sorted(missing_in_tamil):
        print(" -", key)


if missing_in_english:
    print("\nMissing keys in English:")
    for key in sorted(missing_in_english):
        print(" -", key)


if not missing_in_tamil and not missing_in_english:
    print(
        "\nTranslation validation successful: "
        "English and Tamil keys match."
    )
else:
    print("\nTranslation validation failed.")