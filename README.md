# Student Performance Prediction using SVR

## Project Overview

This project predicts student math score using Support Vector Regression (SVR).

The model uses student information and exam-related features to estimate the final math score.

---

## Dataset

Student Performance Dataset

Target:

math score

Features:

- gender
- parental level of education
- lunch
- test preparation course
- reading score
- writing score

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib

---

## Workflow

1. Load dataset
2. Data preprocessing
3. Label encoding
4. Train-test split
5. Feature scaling
6. SVR model
7. Prediction
8. R² evaluation
9. Save model
10. Deploy using Streamlit

---

## Evaluation Metrics

- Mean Squared Error
- R² Score

---

## Run Project

Install packages:

pip install -r requirements.txt

Run:

streamlit run app.py

---

## Project Structure

StudentSVR/

├── StudentsPerformance.csv  
├── notebook.ipynb  
├── model.pkl  
├── scaler.pkl  
├── app.py  
├── requirements.txt  
└── README.md