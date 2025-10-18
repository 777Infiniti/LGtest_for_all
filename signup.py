import sqlite3
import hashlib
import re

# Функция для создания базы данных и таблицы
def init_db():
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Функция для хеширования пароля
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Функция для проверки формата email
def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

# Функция регистрации
def register(username, email, password):
    if not username or not email or not password:
        return "Все поля обязательны"
    
    if not is_valid_email(email):
        return "Неверный формат email"
    
    if len(password) < 6:
        return "Пароль должен быть не менее 6 символов"
    
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    try:
        # Проверка, существует ли пользователь
        cursor.execute('SELECT username, email FROM users WHERE username = ? OR email = ?', (username, email))
        if cursor.fetchone():
            return "Имя пользователя или email уже заняты"
        
        # Хеширование пароля и сохранение пользователя
        hashed_password = hash_password(password)
        cursor.execute('INSERT INTO users (username, email, password) VALUES (?, ?, ?)',
                      (username, email, hashed_password))
        conn.commit()
        return "Регистрация успешна"
    
    except sqlite3.Error:
        return "Ошибка при регистрации"
    finally:
        conn.close()

# Функция логина
def login(username, password):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    try:
        hashed_password = hash_password(password)
        cursor.execute('SELECT username FROM users WHERE username = ? AND password = ?',
                      (username, hashed_password))
        user = cursor.fetchone()
        
        if user:
            return "Вход успешен"
        else:
            return "Неверное имя пользователя или пароль"
    
    except sqlite3.Error:
        return "Ошибка при входе"
    finally:
        conn.close()

# Пример использования
def main():
    # Инициализация базы данных
    init_db()
    
    # Пример регистрации
    print("Регистрация:")
    print(register("user1", "user1@example.com", "password123"))
    
    # Пример логина
    print("\nЛогин:")
    print(login("user1", "password123"))
    print(login("user1", "wrongpassword"))  # Неверный пароль
    
    # Пример ошибки регистрации (дубликат)
    print("\nПопытка повторной регистрации:")
    print(register("user1", "user1@example.com", "password123"))

if __name__ == "__main__":
    main()