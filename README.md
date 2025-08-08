# WealthWhisper

Современное веб-приложение для управления личными финансами с использованием метода конвертов и геймификации.

## 🚀 Технологии

### Backend
- **FastAPI** - современный веб-фреймворк для Python
- **PostgreSQL** - основная база данных
- **Redis** - кеширование и сессии
- **SQLAlchemy** - ORM для работы с базой данных
- **Pydantic** - валидация данных
- **JWT** - аутентификация
- **2FA** - двухфакторная аутентификация с TOTP

### Frontend
- **Vue.js 3** - прогрессивный JavaScript фреймворк
- **TypeScript** - типизированный JavaScript
- **Tailwind CSS** - utility-first CSS фреймворк
- **Pinia** - управление состоянием
- **Vue Router** - маршрутизация

### DevOps
- **Docker** - контейнеризация
- **Docker Compose** - оркестрация контейнеров
- **Nginx** - обратный прокси

## 📋 Функции

- ✅ Регистрация и аутентификация пользователей
- ✅ Двухфакторная аутентификация (2FA)
- ✅ Метод конвертов для управления бюджетом
- ✅ Отслеживание транзакций
- ✅ Детальная аналитика и отчеты
- ✅ Современный адаптивный дизайн
- ✅ Безопасное хранение данных

## 🛠 Установка и запуск

### Предварительные требования
- Docker и Docker Compose
- Git

### Быстрый старт

1. **Клонируйте репозиторий:**
```bash
git clone <your-repo-url>
cd WealthWhisper
```

2. **Создайте файл .env:**
```bash
# База данных
POSTGRES_PASSWORD=wealthwhisper123
DATABASE_URL=postgresql+asyncpg://wealthwhisper_user:wealthwhisper123@postgres:5432/wealthwhisper

# Redis
REDIS_URL=redis://redis:6379

# Безопасность (замените на свои секретные ключи)
SECRET_KEY=your-secret-key-here
ENCRYPTION_KEY=your-encryption-key-here

# JWT
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# 2FA
TOTP_ISSUER=WealthWhisper
TOTP_ALGORITHM=SHA1
TOTP_DIGITS=6
TOTP_PERIOD=30

# CORS
ALLOWED_ORIGINS=["http://localhost:3000","http://localhost:8080","http://localhost:80","http://localhost"]
ALLOWED_HOSTS=["localhost","127.0.0.1"]

# Логирование
LOG_LEVEL=INFO
LOG_FILE=logs/app.log

# Rate Limiting
RATE_LIMIT_PER_MINUTE=60
```

3. **Запустите приложение:**
```bash
docker-compose up --build -d
```

4. **Откройте в браузере:**
- Главный сайт: http://localhost
- API документация: http://localhost:8000/docs
- Backend API: http://localhost:8000

## 📁 Структура проекта

```
WealthWhisper/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/            # API endpoints
│   │   ├── core/           # Конфигурация и утилиты
│   │   ├── crud/           # CRUD операции
│   │   ├── models/         # SQLAlchemy модели
│   │   └── schemas/        # Pydantic схемы
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── frontend/               # Vue.js frontend
│   ├── src/
│   │   ├── components/     # Vue компоненты
│   │   ├── views/          # Страницы
│   │   ├── stores/         # Pinia stores
│   │   ├── services/       # API сервисы
│   │   └── types/          # TypeScript типы
│   ├── Dockerfile
│   └── package.json
├── nginx/                  # Nginx конфигурация
├── docker-compose.yml      # Docker Compose конфигурация
└── README.md
```

## 🔧 Разработка

### Backend разработка
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate     # Windows
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend разработка
```bash
cd frontend
npm install
npm run dev
```

## 🐳 Docker команды

```bash
# Запуск всех сервисов
docker-compose up -d

# Пересборка и запуск
docker-compose up --build -d

# Остановка
docker-compose down

# Просмотр логов
docker-compose logs -f

# Просмотр логов конкретного сервиса
docker-compose logs -f backend
```

## 🔐 Безопасность

- Все пароли хешируются с использованием bcrypt
- JWT токены для аутентификации
- Двухфакторная аутентификация с TOTP
- Шифрование чувствительных данных
- CORS настройки для безопасности
- Rate limiting для защиты от атак

## 📝 Лицензия

MIT License

## 🤝 Вклад в проект

1. Fork репозитория
2. Создайте feature branch (`git checkout -b feature/amazing-feature`)
3. Commit изменения (`git commit -m 'Add amazing feature'`)
4. Push в branch (`git push origin feature/amazing-feature`)
5. Откройте Pull Request

## 📞 Поддержка

Если у вас есть вопросы или проблемы, создайте issue в репозитории. 