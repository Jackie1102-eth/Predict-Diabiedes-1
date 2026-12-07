import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score


df = pd.read_csv('diabetes.csv')

# Các chỉ số y tế không thể bằng 0 -> thay bằng giá trị trung vị (median)
for col in ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']:
    df[col] = df[col].replace(0, np.nan)
    df[col] = df[col].fillna(df[col].median())


X = df.drop('Outcome', axis=1)
y = df['Outcome']

# 80% dữ liệu để học, 20% dữ liệu để kiểm tra
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ==========================================
# BƯỚC 3: HUẤN LUYỆN CÂY QUYẾT ĐỊNH
# ==========================================
# Giới hạn max_depth=3 để cây không bị học vẹt (overfitting) và vẽ hình nhìn rất rõ
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)

# ==========================================
# BƯỚC 4: ĐÁNH GIÁ & XUẤT HÌNH ẢNH CÂY
# ==========================================
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print("=" * 45)
print(f"ĐỘ CHÍNH XÁC TRÊN TẬP TEST: {acc * 100:.2f}%")
print("=" * 45)

# Vẽ cây quyết định và lưu vào file ảnh để dán vào báo cáo/slide
plt.figure(figsize=(16, 8))
plot_tree(
    model, 
    feature_names=list(X.columns), 
    class_names=['Không Bệnh', 'Có Bệnh'], 
    filled=True, 
    rounded=True,
    fontsize=10
)
plt.title("Cây Quyết Định Dự Đoán Bệnh Tiểu Đường (Độ sâu = 3)", fontsize=14)
plt.tight_layout()
plt.savefig("cay_quyet_dinh.png", dpi=300)
print("Đã xuất hình ảnh cây quyết định thành công: cay_quyet_dinh.png")
