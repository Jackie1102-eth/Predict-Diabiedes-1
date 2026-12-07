import joblib
import pandas as pd
import sys

# 1. Tải mô hình đã lưu từ trước (chạy siêu nhanh, chỉ mất 0.01 giây)
data = joblib.load('diabetes_model.pkl')
model = data['model']
feature_names = data['features']
median_values = data['median_values']

def predict_patient(pregnancies, glucose, blood_pressure, skin_thickness, insulin, bmi, dpf, age):
    """
    Hàm nhận các chỉ số của 1 người và đưa ra chẩn đoán ngay lập tức
    """
    input_dict = {
        'Pregnancies': pregnancies,
        'Glucose': glucose if glucose > 0 else median_values['Glucose'],
        'BloodPressure': blood_pressure if blood_pressure > 0 else median_values['BloodPressure'],
        'SkinThickness': skin_thickness if skin_thickness > 0 else median_values['SkinThickness'],
        'Insulin': insulin if insulin > 0 else median_values['Insulin'],
        'BMI': bmi if bmi > 0 else median_values['BMI'],
        'DiabetesPedigreeFunction': dpf,
        'Age': age
    }
    df_single = pd.DataFrame([input_dict])[feature_names]
    
    # Dự đoán (0: Không bệnh, 1: Có bệnh)
    ket_qua = model.predict(df_single)[0]
    xac_suat = model.predict_proba(df_single)[0]
    
    return ket_qua, xac_suat

def run_sample_demo():
    print("=" * 65)
    print("DEMO NHẬN DIỆN DỮ LIỆU BỆNH NHÂN MỚI (KHÔNG CẦN TRAIN LẠI)")
    print("=" * 65)

    tests = [
        {
            "ten": "Bệnh nhân A (Chỉ số khỏe mạnh: Đường huyết 85, BMI 23.5)",
            "data": (1, 85, 66, 29, 0, 23.5, 0.35, 22)
        },
        {
            "ten": "Bệnh nhân B (Nguy cơ cao: Đường huyết 175, BMI 37.4, Tuổi 52)",
            "data": (5, 175, 88, 30, 160, 37.4, 0.75, 52)
        }
    ]

    for t in tests:
        pred, prob = predict_patient(*t["data"])
        chuan_doan = "🔴 CÓ NGUY CƠ TIỂU ĐƯỜNG" if pred == 1 else "🟢 BÌNH THƯỜNG (KHÔNG BỆNH)"
        print(f"\n[{t['ten']}]")
        print(f"-> Kết luận mô hình: {chuan_doan}")
        print(f"-> Độ tin cậy: Không bệnh {prob[0]*100:.1f}% | Có bệnh {prob[1]*100:.1f}%")
    print("=" * 65)

def run_interactive():
    print("\n--- NHẬP CHỈ SỐ CỦA BỆNH NHÂN MỚI ĐỂ DỰ ĐOÁN NGAY ---")
    try:
        preg = float(input("1. Số lần mang thai (Pregnancies): "))
        glu = float(input("2. Nồng độ đường huyết (Glucose, mg/dL): "))
        bp = float(input("3. Huyết áp (Blood Pressure, mm Hg): "))
        skin = float(input("4. Độ dày nếp da (Skin Thickness, mm - nếu không có nhập 0): "))
        ins = float(input("5. Insulin (mu U/ml - nếu không có nhập 0): "))
        bmi = float(input("6. Chỉ số BMI (Cân nặng / chiều cao^2): "))
        dpf = float(input("7. Hệ số di truyền tiểu đường (DPF, vd 0.35): "))
        age = float(input("8. Tuổi (Age): "))
        
        pred, prob = predict_patient(preg, glu, bp, skin, ins, bmi, dpf, age)
        chuan_doan = "🔴 CÓ NGUY CƠ TIỂU ĐƯỜNG" if pred == 1 else "🟢 BÌNH THƯỜNG (KHÔNG BỆNH)"
        print("\n" + "=" * 45)
        print(f"KẾT QUẢ DỰ ĐOÁN: {chuan_doan}")
        print(f"Tỉ lệ xác suất : Không bệnh {prob[0]*100:.1f}% | Có bệnh {prob[1]*100:.1f}%")
        print("=" * 45)
    except Exception as e:
        print("Lỗi nhập liệu:", e)

if __name__ == '__main__':
    run_sample_demo()
    if len(sys.argv) > 1 and sys.argv[1] == '--input':
        run_interactive()
    else:
        print("\n[MẸO]: Chạy 'python predict.py --input' nếu bạn muốn tự gõ tay từng chỉ số từ bàn phím!")
