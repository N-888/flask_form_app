"""
Основной файл приложения Flask.
Содержит весь код в одном файле для простоты.
"""

# Импортируем необходимые модули Flask
from flask import Flask, render_template, request

# Создаем экземпляр приложения Flask
app = Flask(__name__)

# Устанавливаем секретный ключ для защиты сессий
app.config['SECRET_KEY'] = 'ваш_секретный_ключ_здесь'

# Создаем список для хранения данных пользователей
users_data = []


@app.route('/', methods=['GET', 'POST'])
def index():
    """
    Главная функция обработки запросов.
    Обрабатывает GET (отображение страницы) и POST (получение данных из формы) запросы.
    """

    # Проверяем, является ли запрос POST (пользователь отправил форму)
    if request.method == 'POST':
        # Извлекаем данные из формы по именам полей
        name = request.form.get('name')
        city = request.form.get('city')
        hobby = request.form.get('hobby')
        age = request.form.get('age')

        # Проверяем, что все поля заполнены
        if name and city and hobby and age:
            # Создаем словарь с данными пользователя
            user_info = {
                'name': name,
                'city': city,
                'hobby': hobby,
                'age': age
            }

            # Добавляем словарь в список пользователей
            users_data.append(user_info)

    # Отображаем HTML-шаблон с передачей данных
    return render_template('index.html', users=users_data)


if __name__ == '__main__':
    """
    Точка входа в приложение.
    Запускается только если файл выполняется напрямую.
    """
    # Запускаем веб-сервер Flask
    app.run(debug=True, host='0.0.0.0', port=5000)