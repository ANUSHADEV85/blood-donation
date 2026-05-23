import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report

# Step 1: Read CSV
df = pd.read_csv(r'C:\Users\hp\PycharmProjects\blood_donation\ds\blood-train.csv')  # 🔁 Replace with your actual CSV file path

# Step 2: Drop ID column (not useful for prediction)
df = df.drop('ID', axis=1)

# Step 3: Split features (X) and label (y)
X = df.drop('Made Donation in March 2007', axis=1)
y = df['Made Donation in March 2007']

# Step 4: Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Step 5: Initialize and train KNN
knn = KNeighborsClassifier(n_neighbors=1)
knn.fit(X, y)

def predict_frequent_doner(res):
    r=knn.predict(res)[0]
    return r