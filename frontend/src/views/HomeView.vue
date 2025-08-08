<template>
  <div class="min-h-screen bg-white">
    <!-- Header -->
    <header class="bg-white border-b border-gray-100">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between items-center py-6">
          <!-- Logo -->
          <div class="flex items-center">
            <div class="w-10 h-10 bg-gradient-to-r from-blue-600 to-green-500 rounded-lg flex items-center justify-center mr-3">
              <svg class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 10h18M7 15h1m4 0h1m-7 4h12a3 3 0 003-3V8a3 3 0 00-3-3H6a3 3 0 00-3 3v8a3 3 0 003 3z"></path>
              </svg>
            </div>
            <span class="text-2xl font-bold text-gray-900">WealthWhisper</span>
          </div>

          <!-- Navigation -->
          <nav class="hidden md:flex space-x-8">
            <a href="#features" class="text-gray-600 hover:text-gray-900 transition-colors">Функции</a>
            <a href="#about" class="text-gray-600 hover:text-gray-900 transition-colors">О нас</a>
            <a href="#contact" class="text-gray-600 hover:text-gray-900 transition-colors">Контакты</a>
          </nav>

          <!-- Auth Buttons -->
          <div class="flex items-center space-x-4">
            <router-link to="/login" class="text-gray-600 hover:text-gray-900 transition-colors">
              Вход
            </router-link>
            <router-link to="/register" class="bg-gradient-to-r from-blue-600 to-green-500 text-white px-6 py-2 rounded-lg hover:shadow-lg transition-all">
              Регистрация
            </router-link>
          </div>
        </div>
      </div>
    </header>

    <!-- Hero Section -->
    <section class="relative overflow-hidden bg-white py-20">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
          <!-- Left Content -->
          <div class="space-y-8">
            <!-- Badge -->
            <div class="inline-flex items-center px-3 py-1 rounded-full text-sm font-medium bg-green-100 text-green-800">
              <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"></path>
              </svg>
              Новый подход к финансам
            </div>

            <!-- Main Heading -->
            <h1 class="text-5xl lg:text-6xl font-bold text-gray-900 leading-tight">
              Управляйте финансами 
              <span class="text-blue-600">умно</span> и 
              <span class="text-green-500">просто</span>
            </h1>

            <!-- Description -->
            <p class="text-xl text-gray-600 leading-relaxed">
              WealthWhisper — это не просто трекер расходов. Это ваш персональный финансовый коуч, 
              который поможет изменить привычки и достичь финансовых целей через геймификацию и 
              поведенческую экономику.
            </p>

            <!-- CTA Buttons -->
            <div class="flex flex-col sm:flex-row gap-4">
              <router-link to="/register" class="inline-flex items-center px-8 py-4 bg-gradient-to-r from-blue-600 to-green-500 text-white font-semibold rounded-lg hover:shadow-lg transition-all">
                Начать бесплатно
                <svg class="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"></path>
                </svg>
              </router-link>
              <button class="inline-flex items-center px-8 py-4 border border-gray-300 text-gray-700 font-semibold rounded-lg hover:bg-gray-50 transition-all">
                Посмотреть демо
              </button>
            </div>
          </div>

          <!-- Right Graphic -->
          <div class="relative">
            <div class="w-full h-96 bg-gradient-to-br from-teal-600 to-green-400 rounded-2xl relative overflow-hidden">
              <!-- Abstract Background -->
              <div class="absolute inset-0 opacity-20">
                <div class="absolute top-10 left-10 w-20 h-20 bg-white rounded-lg transform rotate-45"></div>
                <div class="absolute bottom-20 right-10 w-16 h-16 bg-white rounded-full"></div>
                <div class="absolute top-1/2 left-1/4 w-12 h-12 bg-white transform rotate-12"></div>
              </div>
              
              <!-- Chart -->
              <div class="absolute inset-0 flex items-center justify-center">
                <div class="w-64 h-32 relative">
                  <!-- Chart Line -->
                  <svg class="w-full h-full" viewBox="0 0 256 128">
                    <path d="M0,100 L50,80 L100,60 L150,40 L200,20 L256,10" 
                          stroke="white" 
                          stroke-width="3" 
                          fill="none" 
                          stroke-linecap="round" 
                          stroke-linejoin="round"/>
                    <!-- Glow effect -->
                    <path d="M0,100 L50,80 L100,60 L150,40 L200,20 L256,10" 
                          stroke="white" 
                          stroke-width="1" 
                          fill="none" 
                          stroke-linecap="round" 
                          stroke-linejoin="round"
                          opacity="0.3"/>
                  </svg>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Features Section -->
    <section id="features" class="py-20 bg-gray-50">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="text-center mb-16">
          <h2 class="text-4xl font-bold text-gray-900 mb-4">Почему WealthWhisper?</h2>
          <p class="text-xl text-gray-600">Инновационные функции для умного управления финансами</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
          <!-- Security Feature -->
          <div class="bg-white p-8 rounded-2xl shadow-sm hover:shadow-md transition-shadow">
            <div class="w-16 h-16 bg-blue-100 rounded-xl flex items-center justify-center mb-6">
              <svg class="w-8 h-8 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z"></path>
              </svg>
            </div>
            <h3 class="text-xl font-semibold text-gray-900 mb-3">Безопасность</h3>
            <p class="text-gray-600">Банковский уровень защиты ваших данных</p>
          </div>

          <!-- Growth Feature -->
          <div class="bg-white p-8 rounded-2xl shadow-sm hover:shadow-md transition-shadow">
            <div class="w-16 h-16 bg-green-100 rounded-xl flex items-center justify-center mb-6">
              <svg class="w-8 h-8 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6"></path>
              </svg>
            </div>
            <h3 class="text-xl font-semibold text-gray-900 mb-3">Рост</h3>
            <p class="text-gray-600">Отслеживание прогресса и достижений</p>
          </div>

          <!-- Automation Feature -->
          <div class="bg-white p-8 rounded-2xl shadow-sm hover:shadow-md transition-shadow">
            <div class="w-16 h-16 bg-yellow-100 rounded-xl flex items-center justify-center mb-6">
              <svg class="w-8 h-8 text-yellow-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"></path>
              </svg>
            </div>
            <h3 class="text-xl font-semibold text-gray-900 mb-3">Автоматизация</h3>
            <p class="text-gray-600">Умные подсказки и автоматизация</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Analytics Section -->
    <section class="py-20 bg-white">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="text-center mb-16">
          <h2 class="text-4xl font-bold text-gray-900 mb-4">Детальная аналитика</h2>
          <p class="text-xl text-gray-600">
            Красивые графики и отчеты помогут понять ваши финансовые привычки и найти возможности для экономии
          </p>
        </div>
      </div>
    </section>

    <!-- CTA Section -->
    <section class="py-20 bg-gradient-to-r from-blue-600 to-green-500">
      <div class="max-w-4xl mx-auto text-center px-4 sm:px-6 lg:px-8">
        <h2 class="text-4xl font-bold text-white mb-4">Готовы начать управлять финансами?</h2>
        <p class="text-xl text-blue-100 mb-8">
          Присоединяйтесь к тысячам пользователей, которые уже достигли финансового благополучия с WealthWhisper
        </p>
        <router-link to="/register" class="inline-flex items-center px-8 py-4 bg-white text-blue-600 font-semibold rounded-lg hover:shadow-lg transition-all">
          Создать аккаунт
        </router-link>
      </div>
    </section>

    <!-- Footer -->
    <footer class="bg-gray-900 text-white py-16">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="grid grid-cols-1 md:grid-cols-4 gap-8">
          <!-- Brand -->
          <div class="col-span-1 md:col-span-2">
            <div class="flex items-center mb-4">
              <div class="w-10 h-10 bg-gradient-to-r from-blue-600 to-green-500 rounded-lg flex items-center justify-center mr-3">
                <svg class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 10h18M7 15h1m4 0h1m-7 4h12a3 3 0 003-3V8a3 3 0 00-3-3H6a3 3 0 00-3 3v8a3 3 0 003 3z"></path>
                </svg>
              </div>
              <span class="text-2xl font-bold">WealthWhisper</span>
            </div>
            <p class="text-gray-400">
              Ваш персональный финансовый коуч для достижения финансового благополучия
            </p>
          </div>

          <!-- Product -->
          <div>
            <h3 class="text-lg font-semibold mb-4">Продукт</h3>
            <ul class="space-y-2">
              <li><a href="#" class="text-gray-400 hover:text-white transition-colors">Дашборд</a></li>
              <li><a href="#" class="text-gray-400 hover:text-white transition-colors">Конверты</a></li>
              <li><a href="#" class="text-gray-400 hover:text-white transition-colors">Транзакции</a></li>
            </ul>
          </div>

          <!-- Support -->
          <div>
            <h3 class="text-lg font-semibold mb-4">Поддержка</h3>
            <ul class="space-y-2">
              <li><a href="#" class="text-gray-400 hover:text-white transition-colors">Справка</a></li>
              <li><a href="#" class="text-gray-400 hover:text-white transition-colors">Документация</a></li>
              <li><a href="#" class="text-gray-400 hover:text-white transition-colors">Сообщество</a></li>
            </ul>
          </div>

          <!-- Contacts -->
          <div>
            <h3 class="text-lg font-semibold mb-4">Контакты</h3>
            <ul class="space-y-2">
              <li><a href="#" class="text-gray-400 hover:text-white transition-colors">Обратная связь</a></li>
              <li><a href="#" class="text-gray-400 hover:text-white transition-colors">Безопасность</a></li>
              <li><a href="#" class="text-gray-400 hover:text-white transition-colors">Политика конфиденциальности</a></li>
            </ul>
          </div>
        </div>

        <div class="border-t border-gray-800 mt-12 pt-8">
          <p class="text-gray-400 text-center">
            © 2024 WealthWhisper. Все права защищены.
          </p>
        </div>
      </div>
    </footer>
  </div>
</template>

<script setup lang="ts">
// Component logic here
</script>
