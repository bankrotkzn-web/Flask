from flask import Flask, jsonify

app = Flask(__name__)

# Эндпоинт 1: Главная страница
@app.route('/')
def home():
    return "Привет! Это мое первое Flask-приложение в Docker-контейнере."

# Эндпоинт 2: Информация о приложении в формате JSON
@app.route('/info')
def info():
    return jsonify({
        "status": "success",
        "version": "1.0",
        "description": "Учебный проект для курса по Docker"
    })

# Эндпоинт 3: Простой калькулятор (сложение двух чисел из URL)
@app.route('/calc/<int:a>/<int:b>')
def calc(a, b):
    return jsonify({
        "a": a,
        "b": b,
        "sum": a + b
    })

if __name__ == '__main__':
    # ВАЖНО: host='0.0.0.0' обязателен для работы внутри Docker!
    app.run(host='0.0.0.0', port=5000)