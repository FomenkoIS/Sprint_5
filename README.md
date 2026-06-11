# автотесты для сервиса Stellar Burgers (Спринт 5)



Содержание проекта

conftest.py - Фикстуры pytest
data.py - Тестовые данные Credentials (логин, пароль) зареганного пользователя
locators.py - Локаторы элементов страниц
generators.py - Генерация случайных тестовых данных через faker
url.py - Ссылки на страницы приложения
requirements.txt - Зависимости проекта
tests - Папка с тестами

Тестируемый функционал

- ✅ Регистрация пользователя (`registration.py`)
- ✅ Авторизация (`login.py`)
- ✅ Выход из аккаунта (`logout.py`)
- ✅ Переход в личный кабинет (`redirect_to_personal_account.py`)
- ✅ Переход с личного кабинета в конструктор (`redirect_from_PA_to_constructor.py`)
- ✅ Переходы внутри конструктора (`constructor.py`)


Установка зависимостей 
pip install -r requirements.txt

Запуск всех тестов с подробным выводом 
pytest -v