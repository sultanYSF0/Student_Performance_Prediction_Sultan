**Student Performance Prediction System**

**Overview**

The Student Performance Prediction System is a machine learning-based web application developed to predict whether a student is likely to pass or fail based on academic and behavioral factors. The project uses data analytics and machine learning algorithms to help educators and institutions identify at-risk students early and improve academic outcomes.
The application was developed using Python, Streamlit, and Scikit-learn, with an interactive dashboard for visualization and prediction.

**Features**

•	Student performance prediction using Machine Learning
•	Interactive Streamlit dashboard
•	Real-time prediction results
•	Data visualization and analytics
•	Feature importance analysis
•	Prediction history tracking
•	Downloadable prediction reports
•	Admin analytics dashboard
•	Secure login authentication
•	Bright and user-friendly interface

**Technologies Used**

•	Python
•	Streamlit
•	Pandas
•	NumPy
•	Scikit-learn
•	Matplotlib
•	Seaborn
•	Joblib

**Machine Learning Models**

The following models were implemented and compared:
•	Random Forest
•	Decision Tree
•	Logistic Regression

The Random Forest model achieved the highest accuracy and was selected as the final model.

**Dataset Features**

The system uses student-related factors such as:
•	Study Hours
•	Attendance
•	Previous Scores
•	Sleep Hours
•	Internet Access
•	Participation Level
•	Assignment Completion
•	Family Support

**System Architecture**

The workflow of the system is:
1.	User inputs student information
2.	Data is processed and cleaned
3.	Machine learning model analyzes the data
4.	Prediction is generated
5.	Results are displayed on the dashboard

**Installation Guide**

1. Navigate to Project Folder
cd student-performance-prediction
2. Create Virtual Environment
python -m venv venv
3. Activate Virtual Environment
Windows
venv\Scripts\activate
Mac/Linux
source venv/bin/activate
4. Install Dependencies
pip install -r requirements.txt
5. Run the Application
streamlit run app.py

**Project Structure**

Student_Performance_Prediction/
│
├── app.py
├── requirements.txt
├── README.md
├── model/
│   ├── trained_model.pkl
│
├── data/
│   ├── student_data.csv
│
├── src/
│   ├── train_model.py
│   ├── preprocessing.py
│   ├── prediction.py
│
├── pages/
│   ├── Dashboard.py
│   ├── Analytics.py
│   ├── History.py
│
└── assets/
    ├── images/
    
**Results**

•	Random Forest achieved the best prediction accuracy
•	The system successfully predicts student performance with high reliability
•	Attendance and study hours were among the most important features
•	Interactive visualizations improved user understanding of the data

**Future Improvements**

•	Deploy the application to Streamlit Cloud
•	Add real student database integration
•	Implement email notification alerts
•	Improve explainable AI features
•	Add mobile responsiveness

**Conclusion**

This project demonstrates how machine learning can be used in education to identify struggling students early and support academic success. The system combines predictive analytics, visualization, and user interaction into a practical educational tool.
