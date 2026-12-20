 🏥 Multi Disease Prediction System
 🤖 Machine Learning | Explainable AI | Flask Web Application

  **An Intelligent Healthcare Risk Assessment System Using Machine Learning and Explainable AI**


📌 About the Project

The **Multi Disease Prediction System** is a web-based healthcare risk assessment application developed using Machine Learning and Explainable Artificial Intelligence (XAI).

This system is designed to predict the risk of three major diseases:

- 🩸 Diabetes Prediction
- ❤️ Heart Disease Prediction
- 🎗️ Breast Cancer Prediction

Users can enter relevant clinical and health-related input values to receive machine learning-based predictions and estimated risk percentages.

To improve transparency and understandability, the system integrates Explainable AI techniques such as **SHAP, LIME, and Counterfactual Explanations**.

The application also provides user authentication, prediction history, graphical visualizations, bilingual support, and general health-related suggestions.

 🎯 Project Objectives

- Develop a web-based application for multiple disease risk prediction.
- Apply Machine Learning algorithms to healthcare-related datasets.
- Provide understandable explanations for model predictions.
- Display estimated risk percentages.
- Maintain individual prediction history.
- Provide an easy-to-use interface with English and Tamil support.

## ✨ Key Features

| Feature | Description |
|---|---|
| 🩸 Diabetes Prediction | Estimates diabetes risk using clinical input values. |
| ❤️ Heart Disease Prediction | Predicts heart disease risk based on cardiac parameters. |
| 🎗️ Breast Cancer Prediction | Predicts breast cancer classification using cell measurement features. |
| 📊 Risk Assessment | Displays estimated risk percentages. |
| 🧠 SHAP Explanation | Shows the contribution of input features to predictions. |
| 🔍 LIME Explanation | Provides explanations for individual predictions. |
| 🔄 Counterfactual Explanation | Illustrates how alternative input values may change a prediction. |
| 📜 Prediction History | Stores and displays previous prediction records. |
| 📈 Risk Visualization | Displays graphical representations of prediction history. |
| 🌐 Bilingual Support | Supports English and Tamil languages. |
| 🔐 User Authentication | Provides registration and login functionality. |
| 🥗 Health Suggestions | Displays general diet, exercise, and lifestyle suggestions. |

## 🛠️ Technologies Used

### 💻 Frontend
- HTML5
- CSS3
- JavaScript

 ⚙️ Backend
- Python
- Flask

 🤖 Machine Learning
- Scikit-learn
- NumPy
- Pandas
- Joblib

 🧠 Explainable Artificial Intelligence
- SHAP
- LIME
- Counterfactual Explanations

 🗄️ Database
- SQLite

 📊 Data Visualization
- Matplotlib

🏗️ Project Architecture


                 👤 User
                    |
                    ▼
           🌐 Web Application
                    |
                    ▼
              ⚙️ Flask Backend
                    |
          ┌─────────┼─────────┐
          ▼         ▼         ▼
       Diabetes   Heart     Breast
        Model     Model    Cancer Model
          |         |         |
          └─────────┼─────────┘
                    |
                    ▼
            🤖 ML Predictions
                    |
                    ▼
             🧠 Explainable AI
             ┌──────┼──────┐
             ▼      ▼      ▼
            SHAP   LIME  Counterfactual
                    |
                    ▼
             📊 Results & Risk
                    |
                    ▼
              🗄️ SQLite DB
                    |
                    ▼
             📜 Prediction History


 🔄 Application Workflow

1. 👤 User creates an account or logs in.
2. 🏠 User accesses the dashboard.
3. 🩺 User selects a disease prediction module.
4. 📝 User enters the required clinical input values.
5. 🤖 The trained Machine Learning model processes the inputs.
6. 📊 The system displays the prediction and estimated risk percentage.
7. 🧠 SHAP, LIME, and counterfactual techniques provide prediction explanations.
8. 🗄️ Prediction details are stored in the SQLite database.
9. 📜 Users can view their previous prediction history.

🎉 The application should now be running locally.

## 🧠 Explainable AI Techniques

### 1. SHAP – SHapley Additive exPlanations
SHAP explains how individual input features contribute to a machine learning model's prediction.

### 2. LIME – Local Interpretable Model-Agnostic Explanations
LIME explains individual predictions by creating an interpretable approximation of the model around a particular input.

### 3. Counterfactual Explanations
Counterfactual explanations show alternative input scenarios that could lead to a different model prediction.

## 🔮 Future Enhancements

- 📱 Develop a mobile-friendly application.
- 🏥 Integrate healthcare professional review.
- 📚 Include additional disease prediction models.
- 📄 Generate downloadable prediction reports.
- 🔒 Improve data security and privacy.
- 📈 Improve prediction performance using larger and more diverse datasets.

## ⚠️ Disclaimer

This application is developed for **academic, educational, and research purposes only**.

The predictions and estimated risk percentages generated by this system are not medical diagnoses. The application must not be used as a substitute for professional medical advice, diagnosis, or treatment.

Users should consult qualified healthcare professionals for medical decisions.



## 🙏 Acknowledgement

This project was developed as part of academic learning and practical implementation of Machine Learning, Python Flask development, and Explainable Artificial Intelligence.



