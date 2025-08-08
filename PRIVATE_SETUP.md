# Настройка приватных Docker образов для WealthWhisper

## 🔒 Приватность проекта

Этот гайд поможет вам создать приватные Docker образы, которые будут доступны только вам.

## 📋 Предварительные требования

1. **GitHub аккаунт**
2. **Docker Desktop** (уже установлен)
3. **Git** (для управления репозиторием)

## 🚀 Пошаговая настройка

### Шаг 1: Создание GitHub Personal Access Token

1. Перейдите в [GitHub Settings > Developer settings > Personal access tokens](https://github.com/settings/tokens)
2. Нажмите "Generate new token (classic)"
3. Выберите следующие права:
   - `write:packages` - для загрузки образов
   - `read:packages` - для чтения образов
   - `delete:packages` - для удаления образов (опционально)
4. Скопируйте токен и сохраните его безопасно

### Шаг 2: Настройка переменных окружения

Создайте файл `.env` в корне проекта:

```bash
# GitHub Container Registry
GITHUB_USERNAME=your-github-username
CR_PAT=your-personal-access-token

# База данных
POSTGRES_PASSWORD=your-secure-password

# Безопасность
SECRET_KEY=your-super-secret-key-here
ENCRYPTION_KEY=your-encryption-key-here

# CORS
ALLOWED_ORIGINS=["http://localhost:3000","http://localhost:8080"]
ALLOWED_HOSTS=["localhost","127.0.0.1"]
```

### Шаг 3: Авторизация в GitHub Container Registry

```bash
# Установите переменную окружения
export CR_PAT=your-personal-access-token

# Войдите в registry
echo $CR_PAT | docker login ghcr.io -u your-github-username --password-stdin
```

### Шаг 4: Сборка и загрузка приватных образов

```bash
# Сделайте скрипт исполняемым
chmod +x build-and-push.sh

# Запустите сборку и загрузку
./build-and-push.sh your-github-username
```

### Шаг 5: Запуск приложения с приватными образами

```bash
# Запуск с приватными образами
docker-compose -f docker-compose.prod.yml --env-file .env up -d
```

## 🔐 Управление приватностью

### Просмотр приватных образов

```bash
# Список ваших пакетов
curl -H "Authorization: token $CR_PAT" \
  https://api.github.com/user/packages?package_type=container
```

### Удаление приватных образов

```bash
# Удаление backend образа
docker rmi ghcr.io/your-username/wealthwhisper-backend:latest

# Удаление frontend образа  
docker rmi ghcr.io/your-username/wealthwhisper-frontend:latest
```

### Изменение видимости пакета

1. Перейдите в [GitHub Packages](https://github.com/settings/packages)
2. Найдите ваш пакет
3. Нажмите "Package settings"
4. Измените видимость на "Private" или "Public"

## 🛠️ Команды для разработки

### Локальная сборка (без загрузки)

```bash
# Сборка backend
docker build -t wealthwhisper-backend:local ./backend

# Сборка frontend
docker build -t wealthwhisper-frontend:local ./frontend
```

### Запуск локальных образов

```bash
# Обновите docker-compose.yml для использования локальных образов
docker-compose up -d
```

### Просмотр логов

```bash
# Все сервисы
docker-compose -f docker-compose.prod.yml logs -f

# Конкретный сервис
docker-compose -f docker-compose.prod.yml logs -f backend
```

## 🔍 Проверка работы

После запуска приложение будет доступно:

- **Фронтенд**: http://localhost:3000
- **Бэкенд API**: http://localhost:8000
- **Swagger документация**: http://localhost:8000/docs

## 🚨 Безопасность

1. **Никогда не коммитьте `.env` файл**
2. **Используйте сильные пароли**
3. **Регулярно обновляйте токены**
4. **Мониторьте использование пакетов**

## 📝 Troubleshooting

### Ошибка авторизации
```bash
# Проверьте токен
echo $CR_PAT | docker login ghcr.io -u your-username --password-stdin
```

### Ошибка сборки
```bash
# Очистите кеш Docker
docker system prune -a
```

### Ошибка запуска
```bash
# Проверьте логи
docker-compose -f docker-compose.prod.yml logs
```

## 🎯 Преимущества приватных образов

1. **Безопасность** - только вы имеете доступ
2. **Контроль версий** - полная история изменений
3. **Быстрое развертывание** - готовые образы
4. **Масштабируемость** - легко развернуть на любом сервере 