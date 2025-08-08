#!/bin/bash

# Скрипт для сборки и загрузки приватных Docker образов
# Использование: ./build-and-push.sh [GITHUB_USERNAME]

set -e

# Проверка аргументов
if [ $# -eq 0 ]; then
    echo "Использование: $0 <GITHUB_USERNAME>"
    echo "Пример: $0 your-username"
    exit 1
fi

GITHUB_USERNAME=$1
REGISTRY="ghcr.io"
BACKEND_IMAGE="$REGISTRY/$GITHUB_USERNAME/wealthwhisper-backend"
FRONTEND_IMAGE="$REGISTRY/$GITHUB_USERNAME/wealthwhisper-frontend"

echo "🚀 Начинаем сборку и загрузку приватных образов..."
echo "GitHub Username: $GITHUB_USERNAME"
echo "Registry: $REGISTRY"

# Проверка авторизации в GitHub Container Registry
echo "🔐 Проверка авторизации в GitHub Container Registry..."
if ! echo "$CR_PAT" | docker login ghcr.io -u $GITHUB_USERNAME --password-stdin 2>/dev/null; then
    echo "❌ Ошибка авторизации. Убедитесь что:"
    echo "1. У вас есть Personal Access Token (CR_PAT) с правами write:packages"
    echo "2. Переменная CR_PAT установлена: export CR_PAT=your_token"
    echo "3. Или выполните: echo your_token | docker login ghcr.io -u $GITHUB_USERNAME --password-stdin"
    exit 1
fi

# Сборка backend образа
echo "🔨 Сборка backend образа..."
docker build -t $BACKEND_IMAGE:latest ./backend

# Сборка frontend образа
echo "🔨 Сборка frontend образа..."
docker build -t $FRONTEND_IMAGE:latest ./frontend

# Загрузка образов в registry
echo "📤 Загрузка backend образа..."
docker push $BACKEND_IMAGE:latest

echo "📤 Загрузка frontend образа..."
docker push $FRONTEND_IMAGE:latest

echo "✅ Образы успешно загружены в приватный registry!"
echo ""
echo "📋 Информация об образах:"
echo "Backend: $BACKEND_IMAGE:latest"
echo "Frontend: $FRONTEND_IMAGE:latest"
echo ""
echo "🔒 Образы приватные и доступны только вам"
echo ""
echo "📝 Для запуска обновите docker-compose.yml:"
echo "backend:"
echo "  image: $BACKEND_IMAGE:latest"
echo "frontend:"
echo "  image: $FRONTEND_IMAGE:latest" 