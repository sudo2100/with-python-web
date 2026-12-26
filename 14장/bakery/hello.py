from flask import Flask

app = Flask(__name__)          # 웹 서버(앱) 만들기

@app.route("/")                # 주소 / 로 들어오면
def home():
    return "<h1>안녕하세요, 달콤 빵집입니다!</h1>"

@app.route("/about")           # 주소 /about 으로 들어오면
def about():
    return "<h2>매일 아침 7시에 문을 엽니다.</h2>"

if __name__ == "__main__":
    app.run(debug=True)
