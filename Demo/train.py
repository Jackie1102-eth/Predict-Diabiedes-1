import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

print("--- ĐANG HUẤN LUYỆN MÔ HÌNH ---")
# 1. Đọc dữ liệu
df = pd.read_csv('diabetes.csv')

# 2. Xử lý các số 0 bất thường bằng trung vị (median)
cols = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
median_values = {}
for col in cols:
    df[col] = df[col].replace(0, np.nan)
    median_val = df[col].median()
    df[col] = df[col].fillna(median_val)
    median_values[col] = median_val

# 3. Tách X, y và chia dữ liệu
X = df.drop('Outcome', axis=1)
y = df['Outcome']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Huấn luyện mô hình
model = DecisionTreeClassifier(max_depth=4, random_state=42)
model.fit(X_train, y_train)

# 5. Lưu mô hình và các giá trị trung vị vào file .pkl để dùng lại
model_data = {
    'model': model,
    'features': list(X.columns),
    'median_values': median_values
}
joblib.dump(model_data, 'diabetes_model.pkl')

print("-> Huấn luyện xong!")
print("-> Đã đóng gói mô hình vào file: diabetes_model.pkl")
print("-> Từ giờ bạn chỉ cần chạy predict.py để nhận diện dữ liệu mới bất kỳ lúc nào mà KHÔNG CẦN train lại!")
