# WealthWhisper - Инструкции по установке

## Обзор проекта

WealthWhisper - это инструмент личных финансов с фокусом на безопасности и поведенческой экономике. Проект включает:

- **Бэкенд**: FastAPI + PostgreSQL + Redis
- **Фронтенд**: Vue.js 3 + TypeScript + Tailwind CSS
- **Безопасность**: OAuth 2.0, 2FA, шифрование данных
- **Контейнеризация**: Docker + Docker Compose

## Быстрый запуск с Docker

### 1. Клонирование репозитория
```bash
git clone <repository-url>
cd WealthWhisper
```

### 2. Настройка переменных окружения
Создайте файл `.env` в корне проекта:
```env
# База данных
DATABASE_URL=postgresql+asyncpg://wealthwhisper_user:wealthwhisper_password@postgres:5432/wealthwhisper

# Безопасность
SECRET_KEY=your-super-secret-key-here
ENCRYPTION_KEY=your-encryption-key-here

# Redis
REDIS_URL=redis://redis:6379

# CORS
ALLOWED_ORIGINS=["http://localhost:3000","http://localhost:8080"]

# Trusted Hosts
ALLOWED_HOSTS=["localhost","127.0.0.1"]
```

### 3. Запуск с Docker Compose
```bash
docker-compose up -d
```

Приложение будет доступно по адресам:
- Фронтенд: http://localhost:3000
- Бэкенд API: http://localhost:8000
- Swagger документация: http://localhost:8000/docs

## Разработка без Docker

### Требования
- Python 3.9+
- Node.js 18+
- PostgreSQL 13+
- Redis 6+

### Бэкенд

1. **Установка зависимостей**
```bash
cd backend
pip install -r requirements.txt
```

2. **Настройка базы данных**
```bash
# Создание базы данных
createdb wealthwhisper

# Применение миграций (если есть)
alembic upgrade head
```

3. **Запуск сервера**
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Фронтенд

1. **Установка зависимостей**
```bash
cd frontend
npm install
```

2. **Запуск в режиме разработки**
```bash
npm run dev
```

## Структура проекта

```
WealthWhisper/
├── backend/                 # FastAPI бэкенд
│   ├── app/
│   │   ├── api/v1/         # API эндпоинты
│   │   ├── core/           # Конфигурация и безопасность
│   │   ├── crud/           # CRUD операции
│   │   ├── models/         # SQLAlchemy модели
│   │   └── schemas/        # Pydantic схемы
│   ├── main.py             # Точка входа
│   └── requirements.txt     # Python зависимости
├── frontend/               # Vue.js 3 фронтенд
│   ├── src/
│   │   ├── components/     # Vue компоненты
│   │   ├── stores/         # Pinia stores
│   │   ├── views/          # Страницы
│   │   ├── router/         # Vue Router
│   │   └── types/          # TypeScript типы
│   ├── package.json        # Node.js зависимости
│   └── vite.config.ts      # Vite конфигурация
├── docker-compose.yml      # Docker Compose
├── Dockerfile.backend      # Docker для бэкенда
├── Dockerfile.frontend     # Docker для фронтенда
└── README.md              # Документация
```

## Ключевые функции

### Безопасность
- **OAuth 2.0**: Стандартная аутентификация
- **2FA**: Двухфакторная аутентификация с TOTP
- **Шифрование**: Все конфиденциальные данные зашифрованы
- **Валидация**: Строгая валидация всех входных данных
- **Логирование**: Детальное логирование событий безопасности

### Умный Конверт
- Создание цифровых конвертов для разных категорий расходов
- Настройка лимитов и уведомлений
- Визуализация прогресса бюджетирования
- Проактивные уведомления при приближении к лимиту

### Отслеживание транзакций
- Ручной ввод транзакций
- Обработка скриншотов из банковских приложений
- Автоматическое распознавание текста (OCR)
- Категоризация транзакций

## API Endpoints

### Аутентификация
- `POST /api/v1/auth/login` - OAuth2 вход
- `POST /api/v1/auth/login-with-2fa` - Вход с 2FA
- `GET /api/v1/auth/me` - Информация о пользователе
- `POST /api/v1/auth/2fa/setup` - Настройка 2FA
- `POST /api/v1/auth/2fa/enable` - Включение 2FA
- `POST /api/v1/auth/2fa/disable` - Отключение 2FA

### Конверты
- `GET /api/v1/envelopes` - Список конвертов
- `POST /api/v1/envelopes` - Создание конверта
- `GET /api/v1/envelopes/{id}` - Получение конверта
- `PUT /api/v1/envelopes/{id}` - Обновление конверта
- `DELETE /api/v1/envelopes/{id}` - Удаление конверта

### Транзакции
- `GET /api/v1/transactions` - Список транзакций
- `POST /api/v1/transactions` - Создание транзакции
- `POST /api/v1/transactions/screenshot` - Загрузка скриншота
- `GET /api/v1/transactions/{id}` - Получение транзакции
- `PUT /api/v1/transactions/{id}` - Обновление транзакции
- `DELETE /api/v1/transactions/{id}` - Удаление транзакции

## Развертывание в продакшене

### AWS (рекомендуется)
1. **EC2**: Для размещения приложения
2. **RDS**: Для PostgreSQL базы данных
3. **ElastiCache**: Для Redis
4. **S3**: Для хранения файлов
5. **CloudFront**: Для CDN
6. **Route 53**: Для DNS
7. **Certificate Manager**: Для SSL сертификатов

### Переменные окружения для продакшена
```env
# База данных
DATABASE_URL=postgresql+asyncpg://user:password@rds-endpoint:5432/wealthwhisper

# Redis
REDIS_URL=redis://elasticache-endpoint:6379

# AWS
AWS_ACCESS_KEY_ID=your-access-key
AWS_SECRET_ACCESS_KEY=your-secret-key
AWS_REGION=us-east-1
AWS_S3_BUCKET=wealthwhisper-files

# Безопасность
SECRET_KEY=your-super-secret-production-key
ENCRYPTION_KEY=your-production-encryption-key

# CORS
ALLOWED_ORIGINS=["https://wealthwhisper.com"]

# Trusted Hosts
ALLOWED_HOSTS=["wealthwhisper.com","api.wealthwhisper.com"]
```

## Мониторинг и логирование

### Логирование
- Все события безопасности логируются
- Структурированные логи в JSON формате
- Ротация логов для экономии места

### Мониторинг
- Health check endpoint: `/health`
- Метрики производительности
- Алерты при критических ошибках

## Тестирование

### Бэкенд тесты
```bash
cd backend
pytest
```

### Фронтенд тесты
```bash
cd frontend
npm run test
```

### E2E тесты
```bash
npm run test:e2e
```

## Лицензия

MIT License - см. файл LICENSE для деталей.

## Поддержка

Для вопросов и поддержки создавайте issues в репозитории проекта. 