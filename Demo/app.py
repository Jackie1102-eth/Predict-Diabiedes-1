"""Demo cục bộ so sánh ba mô hình của đồ án 190925."""

import argparse
import math
from random import randint
import threading
import webbrowser

import pandas as pd
from flask import Flask, render_template, request
from werkzeug.serving import make_server

from models.model_utils import train_models


app = Flask(__name__)
models, scores = train_models()
FIELDS = (
    ("Pregnancies", "Số lần mang thai", "lần"),
    ("Glucose", "Glucose", "mg/dL"),
    ("BloodPressure", "Huyết áp", "mmHg"),
    ("SkinThickness", "Độ dày nếp da", "mm"),
    ("Insulin", "Insulin", "µU/mL"),
    ("BMI", "BMI", "kg/m²"),
    ("DiabetesPedigreeFunction", "Hệ số tiền sử gia đình (DPF)", ""),
    ("Age", "Tuổi", "năm"),
)
DEFAULT = (1, 130, 72, 0, 0, 29.5, 0.45, 35)
SAMPLES = {
    "a": (1, 85, 66, 29, 0, 23.5, 0.35, 22),
    "b": (5, 175, 88, 30, 160, 37.4, 0.75, 52),
    "c": (1, 130, 72, 22, 85, 29.5, 0.45, 35),
}
RUN_NAMES = {"a": "Mẫu A", "b": "Mẫu B", "c": "Mẫu C", "random": "Hồ sơ ngẫu nhiên"}


def random_profile():
    """Tạo số liệu giả lập cho 8 ô của demo."""
    return (
        randint(0, 8), randint(75, 190), randint(55, 100), randint(12, 45),
        randint(25, 240), randint(190, 440) / 10, randint(10, 120) / 100,
        randint(21, 68),
    )


def parse_number(name, raw):
    try:
        number = float(raw.strip().replace(",", "."))
    except ValueError:
        raise ValueError("Nhập một giá trị số.") from None
    if not math.isfinite(number) or not 0 <= number <= 1e9:
        raise ValueError("Nhập số hữu hạn từ 0 đến 1 tỷ.")
    if name in {"Pregnancies", "Age"} and not number.is_integer():
        raise ValueError("Nhập số nguyên.")
    if name == "Age" and number == 0:
        raise ValueError("Tuổi phải lớn hơn 0.")
    return number


@app.route("/", methods=["GET", "POST"])
def index():
    run = request.form.get("run")
    numbers = SAMPLES.get(run, DEFAULT)
    if run == "random":
        numbers = random_profile()
    values = {field[0]: str(number) for field, number in zip(FIELDS, numbers)}
    errors = {}
    predictions = {}
    if request.method == "POST":
        if run not in RUN_NAMES:
            values = {name: request.form.get(name, "") for name, _, _ in FIELDS}
        record = {}
        for name, value in values.items():
            try:
                record[name] = parse_number(name, value)
            except ValueError as exc:
                errors[name] = str(exc)
        if not errors:
            row = pd.DataFrame([record], columns=list(values))
            for name, model in models.items():
                raw = model.predict(row)[0]
                predictions[name] = int(raw >= 0.5) if name == "Linear Regression" else int(raw)

    return render_template(
        "index.html", fields=FIELDS, values=values, errors=errors,
        predictions=predictions, scores=scores, run_name=RUN_NAMES.get(run, "Hồ sơ tự nhập"),
    ), (422 if errors else 200)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-browser", action="store_true", help="Chỉ chạy máy chủ.")
    args = parser.parse_args()
    with make_server("127.0.0.1", 0, app) as server:
        url = f"http://127.0.0.1:{server.server_port}"
        print(f"Demo đang chạy tại {url}\nGiữ cửa sổ này mở khi trình bày. Ctrl+C để dừng.", flush=True)
        if not args.no_browser:
            timer = threading.Timer(0.3, webbrowser.open, args=(url,))
            timer.daemon = True
            timer.start()
        server.serve_forever()
