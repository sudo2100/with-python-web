import csv
import os
from datetime import datetime
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)
app.json.ensure_ascii = False             # JSON에 한글을 글자 그대로

MENU = [                                   # 가상의 빵집 메뉴
    {"name": "소금빵", "price": 3000, "today": True},
    {"name": "크루아상", "price": 3500, "today": True},
    {"name": "단팥빵", "price": 2500, "today": False},
    {"name": "바게트", "price": 4000, "today": True},
]

@app.route("/")
def home():
    return render_template("index.html", menu=MENU)

@app.route("/api/menu")                    # 데이터만 돌려주는 주소(API)
def api_menu():
    return jsonify(MENU)

@app.route("/reserve", methods=["GET", "POST"])
def reserve():
    if request.method == "POST":           # [예약하기]를 눌렀을 때
        name = request.form["name"]
        phone = request.form["phone"]
        item = request.form["item"]
        count = int(request.form["count"])
        new_file = not os.path.exists("reservations.csv")
        with open("reservations.csv", "a", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f)
            if new_file:
                writer.writerow(["시각", "이름", "연락처", "메뉴", "개수"])
            writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M"), name, phone, item, count])
        return render_template("thanks.html", name=name, item=item, count=count)
    return render_template("reserve.html", menu=MENU)   # 처음 열었을 때(GET)

if __name__ == "__main__":
    app.run(debug=True)
