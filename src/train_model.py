import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib

# Load dataset
df = pd.read_csv("data/student_performance_dataset.csv")

# Drop unnecessary columns
df = df.drop(columns=["StudentID", "FullName", "EnrollmentDate"])

# Encode categorical columns
label_encoders = {}

categorical_columns = [
    "Gender",
    "Department",
    "InternetAccess",
    "Scholarship",
    "RiskLevel"
]

for col in categorical_columns:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = le

# Features and target
X = df.drop("RiskLevel", axis=1)
y = df["RiskLevel"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", accuracy)

print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

# Save model
joblib.dump(model, "models/student_model.pkl")

# Save encoders
joblib.dump(label_encoders, "models/label_encoders.pkl")

print("\nModel saved successfully.")