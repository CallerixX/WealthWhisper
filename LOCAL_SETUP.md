# 🚀 Запуск WealthWhisper без Docker

## 📋 Требования

- Python 3.9+
- Node.js 18+
- PostgreSQL 13+

## 🔧 Установка и запуск

### 1. Установите PostgreSQL

1. **Скачайте PostgreSQL** с [официального сайта](https://www.postgresql.org/download/windows/)
2. **Установите** с паролем: `wealthwhisper123`
3. **Запомните порт**: 5432

### 2. Запустите Backend

```powershell
# Перейдите в папку backend
cd C:\Users\calle\PycharmProjects\WealthWhisper\backend

# Создайте виртуальное окружение
python -m venv venv

# Активируйте окружение
venv\Scripts\Activate.ps1

# Установите зависимости
pip install -r requirements.txt

# Создайте файл .env
echo "DATABASE_URL=postgresql+asyncpg://wealthwhisper_user:wealthwhisper123@localhost:5432/wealthwhisper" > .env
echo "SECRET_KEY=your-secret-key-change-this-123456789" >> .env
echo "ENCRYPTION_KEY=your-encryption-key-change-this-123456789" >> .env

# Запустите сервер
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 3. Запустите Frontend

Откройте новое окно PowerShell:

```powershell
# Перейдите в папку frontend
cd C:\Users\calle\PycharmProjects\WealthWhisper\frontend

# Установите зависимости
npm install

# Запустите сервер разработки
npm run dev
```

### 4. Проверьте работу

Откройте браузер:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API документация**: http://localhost:8000/docs

## 🛠️ Управление

### Остановить Backend
Нажмите `Ctrl + C` в окне с backend

### Остановить Frontend
Нажмите `Ctrl + C` в окне с frontend

### Перезапустить
Повторите команды запуска

## 🐛 Если что-то не работает

### Проблема с PostgreSQL
1. Проверьте, что PostgreSQL запущен
2. Создайте базу данных:
   ```sql
   CREATE DATABASE wealthwhisper;
   CREATE USER wealthwhisper_user WITH PASSWORD 'wealthwhisper123';
   GRANT ALL PRIVILEGES ON DATABASE wealthwhisper TO wealthwhisper_user;
   ```

### Проблема с Python
```powershell
# Обновите pip
python -m pip install --upgrade pip

# Переустановите зависимости
pip install -r requirements.txt --force-reinstall
```

### Проблема с Node.js
```powershell
# Очистите кеш npm
npm cache clean --force

# Переустановите зависимости
rm -rf node_modules
npm install
```

## 🎯 Преимущества локального запуска

1. **Быстрее** - нет накладных расходов Docker
2. **Проще отладка** - прямой доступ к файлам
3. **Меньше ресурсов** - не нужна виртуализация
4. **Гибкость** - можно легко изменять код

## 📝 Полезные команды

### Проверить статус сервисов
```powershell
# PostgreSQL
Get-Service postgresql*

# Python
python --version

# Node.js
node --version
npm --version
```

### Очистить кеш
```powershell
# Python
pip cache purge

# Node.js
npm cache clean --force
``` 