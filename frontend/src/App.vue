<template>
  <div id="app" class="min-h-screen bg-background">
    <!-- Header -->
    <header class="border-b border-border bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/60 sticky top-0 z-50">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between items-center h-16">
          <!-- Logo -->
          <div class="flex items-center space-x-2">
            <div class="w-8 h-8 bg-gradient-primary rounded-lg flex items-center justify-center">
              <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 10h18M7 15h1m4 0h1m-7 4h12a3 3 0 003-3V8a3 3 0 00-3-3H6a3 3 0 00-3 3v8a3 3 0 003 3z"></path>
              </svg>
            </div>
            <span class="text-xl font-bold gradient-text">
              WealthWhisper
            </span>
          </div>

          <!-- Desktop Navigation -->
          <div class="hidden md:flex items-center space-x-8">
            <router-link to="/" class="text-foreground hover:text-primary transition-colors">
              Главная
            </router-link>
            <router-link to="/dashboard" class="text-foreground hover:text-primary transition-colors">
              Дашборд
            </router-link>
            <router-link to="/envelopes" class="text-foreground hover:text-primary transition-colors">
              Конверты
            </router-link>
            <router-link to="/transactions" class="text-foreground hover:text-primary transition-colors">
              Транзакции
            </router-link>
          </div>

          <!-- Auth Buttons -->
          <div class="hidden md:flex items-center space-x-4">
            <template v-if="!authStore.isAuthenticated">
              <router-link to="/login" class="btn-outline">
                Вход
              </router-link>
              <router-link to="/register" class="btn-primary">
                Регистрация
              </router-link>
            </template>
            <template v-else>
              <div class="flex items-center space-x-4">
                <button class="p-2 hover:bg-accent rounded-lg transition-colors">
                  <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 17h5l-5 5v-5z"></path>
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 7h6m0 10v-3m-3 3h.01M9 17h.01M9 14h.01M9 11h.01M9 8h.01"></path>
                  </svg>
                </button>
                <button class="p-2 hover:bg-accent rounded-lg transition-colors">
                  <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z"></path>
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"></path>
                  </svg>
                </button>
                <button @click="authStore.logout" class="btn-outline">
                  <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"></path>
                  </svg>
                  Выход
                </button>
              </div>
            </template>
          </div>

          <!-- Mobile menu button -->
          <div class="md:hidden">
            <button @click="isMobileMenuOpen = !isMobileMenuOpen" class="p-2 hover:bg-accent rounded-lg transition-colors">
              <svg v-if="!isMobileMenuOpen" class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"></path>
              </svg>
              <svg v-else class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
              </svg>
            </button>
          </div>
        </div>

        <!-- Mobile Navigation -->
        <div v-if="isMobileMenuOpen" class="md:hidden border-t border-border bg-background/95 backdrop-blur">
          <div class="px-2 pt-2 pb-3 space-y-1">
            <router-link to="/" class="block px-3 py-2 text-foreground hover:text-primary transition-colors">
              Главная
            </router-link>
            <router-link to="/dashboard" class="block px-3 py-2 text-foreground hover:text-primary transition-colors">
              Дашборд
            </router-link>
            <router-link to="/envelopes" class="block px-3 py-2 text-foreground hover:text-primary transition-colors">
              Конверты
            </router-link>
            <router-link to="/transactions" class="block px-3 py-2 text-foreground hover:text-primary transition-colors">
              Транзакции
            </router-link>
            <div class="flex flex-col gap-2 px-3 pt-4">
              <template v-if="!authStore.isAuthenticated">
                <router-link to="/login" class="btn-outline w-full text-center">
                  Вход
                </router-link>
                <router-link to="/register" class="btn-primary w-full text-center">
                  Регистрация
                </router-link>
              </template>
              <template v-else>
                <button @click="authStore.logout" class="btn-outline w-full">
                  <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"></path>
                  </svg>
                  Выход
                </button>
              </template>
            </div>
          </div>
        </div>
      </div>
    </header>

    <!-- Main Content -->
    <main class="flex-1">
      <router-view />
    </main>

    <!-- Footer -->
    <footer class="border-t border-border bg-muted/30 py-12 mt-auto">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="grid md:grid-cols-4 gap-8">
          <div class="space-y-4">
            <div class="flex items-center gap-2">
              <span class="text-xl font-bold gradient-text">
                WealthWhisper
              </span>
            </div>
            <p class="text-sm text-muted-foreground">
              Ваш персональный финансовый коуч для достижения финансового благополучия
            </p>
          </div>
          
          <div>
            <h3 class="font-semibold mb-4">Продукт</h3>
            <ul class="space-y-2 text-sm text-muted-foreground">
              <li><router-link to="/dashboard" class="hover:text-primary transition-colors">Дашборд</router-link></li>
              <li><router-link to="/envelopes" class="hover:text-primary transition-colors">Конверты</router-link></li>
              <li><router-link to="/transactions" class="hover:text-primary transition-colors">Транзакции</router-link></li>
            </ul>
          </div>
          
          <div>
            <h3 class="font-semibold mb-4">Поддержка</h3>
            <ul class="space-y-2 text-sm text-muted-foreground">
              <li><a href="#" class="hover:text-primary transition-colors">Справка</a></li>
              <li><a href="#" class="hover:text-primary transition-colors">Документация</a></li>
              <li><a href="#" class="hover:text-primary transition-colors">Сообщество</a></li>
            </ul>
          </div>
          
          <div>
            <h3 class="font-semibold mb-4">Контакты</h3>
            <ul class="space-y-2 text-sm text-muted-foreground">
              <li><a href="#" class="hover:text-primary transition-colors">Обратная связь</a></li>
              <li><a href="#" class="hover:text-primary transition-colors">Безопасность</a></li>
              <li><a href="#" class="hover:text-primary transition-colors">Политика конфиденциальности</a></li>
            </ul>
          </div>
        </div>
        
        <div class="border-t border-border mt-8 pt-8 text-center text-sm text-muted-foreground">
          <p>&copy; 2024 WealthWhisper. Все права защищены.</p>
        </div>
      </div>
    </footer>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()
const isMobileMenuOpen = ref(false)
</script>

<style>
#app {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}
</style> 