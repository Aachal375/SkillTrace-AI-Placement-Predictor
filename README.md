# 🎓 SkillTrace – AI-Powered Placement Readiness Predictor

# About the Project

SkillTrace is an AI-powered placement prediction system developed using Machine Learning. It predicts student placement outcomes based on academic performance and other student-related factors.

The main idea behind this project is to understand placement trends and explore which factors are associated with student placement outcomes.

## Project Objectives

- Predict student placement outcomes using Machine Learning.
- Analyze academic and other factors related to placement.
- Compare the performance of different classification models.
- Study model performance across gender and degree-type groups.
- Build an interactive application for placement prediction.

## Dataset

The project uses the Campus Recruitment Dataset.

- **Dataset Source:** [Kaggle – Factors Affecting Campus Placement](https://www.kaggle.com/datasets/benroshan/factors-affecting-campus-placement)
- **Total Records:** 215
- **Features:** Academic scores, gender, education background, work experience, and MBA specialization.
- **Target Variable:** `status` (Placed / Not Placed)

## Technologies and Libraries Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
- Jupyter Notebook

## Project Workflow

The project was developed through the following stages:

1. Data Collection
2. Data Inspection and Cleaning
3. Exploratory Data Analysis (EDA)
4. Data Preprocessing
5. Feature Encoding and Scaling
6. Model Training
7. Model Evaluation
8. Feature Importance Analysis
9. Group-wise Performance Analysis
10. Streamlit Application Development

## Machine Learning Models

I implemented and compared two classification algorithms:

**1. Logistic Regression**

A classification algorithm used to predict student placement outcomes.

**2. Random Forest Classifier**

An ensemble learning algorithm that combines multiple decision trees to make predictions.

## Model Evaluation

Both models were evaluated using the following performance metrics:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

These metrics were used to compare the models and understand their classification performance.

## Group Analysis

I also examined model performance across different student groups using the available dataset features.

The analysis includes:

- Gender
- Degree Type

This helps identify differences in prediction performance across groups. Since the test dataset is relatively small, the group-wise results should be interpreted cautiously.

## Streamlit Application

SkillTrace includes an interactive Streamlit application where users can enter student details and receive placement predictions from both trained models:

- Logistic Regression
- Random Forest

The application provides a simple interface for exploring the model predictions.

## Project Structure

The project is organized into four main folders to keep the code, dataset, trained models, and analysis notebook separate.

- **App:** Contains the Streamlit application (`app.py`).
- **Data:** Contains the campus placement dataset.
- **Models:** Stores the trained Logistic Regression and Random Forest models along with the preprocessing file.
- **Notebooks:** Contains the Jupyter Notebook used for data analysis, preprocessing, model training, and evaluation.

## How to Run the Project

Follow these steps to run SkillTrace on your computer.

**1. Download the project**

Clone the repository using:

git clone https://github.com/Aachal375/SkillTrace-AI-Placement-Predictor.git


**2. Open the project folder**

cd SkillTrace-AI-Placement-Predictor


**3. Install the required Python libraries**


pip install pandas numpy matplotlib seaborn scikit-learn joblib streamlit


**4. Start the application**

python -m streamlit run App/app.py

Once the command runs, Streamlit will open the SkillTrace application in your browser.


**Note:** The application uses the trained model files stored in the `Models` folder.

## Disclaimer

SkillTrace provides predictions based on patterns learned from the available dataset. These predictions are estimates and do not guarantee actual placement outcomes. They should not be used as the sole basis for placement decisions.

## Developer

**Aachal Shah**

- GitHub: [Aachal375](https://github.com/Aachal375)

---

*SkillTrace – AI-Powered Placement Readiness Predictor*
