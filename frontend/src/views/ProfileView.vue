<template>
  <div class="container mx-auto px-4 py-8">
    <div class="max-w-4xl mx-auto">
      <h1 class="text-3xl font-bold text-gray-900 mb-8">Профиль</h1>

      <div class="grid md:grid-cols-2 gap-8">
        <!-- Информация о пользователе -->
        <div class="bg-white rounded-lg shadow-lg p-6">
          <h2 class="text-xl font-semibold mb-6">Информация о пользователе</h2>
          
          <form @submit.prevent="updateProfile" class="space-y-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Email</label>
              <input
                v-model="profileForm.email"
                type="email"
                required
                class="w-full px-3 py-2 border border-gray-300 rounded-md"
              />
            </div>

            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Имя</label>
              <input
                v-model="profileForm.name"
                type="text"
                class="w-full px-3 py-2 border border-gray-300 rounded-md"
              />
            </div>

            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Валюта</label>
              <select v-model="profileForm.currency" class="w-full px-3 py-2 border border-gray-300 rounded-md">
                <option value="RUB">Российский рубль (₽)</option>
                <option value="USD">Доллар США ($)</option>
                <option value="EUR">Евро (€)</option>
              </select>
            </div>

            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Часовой пояс</label>
              <select v-model="profileForm.timezone" class="w-full px-3 py-2 border border-gray-300 rounded-md">
                <option value="Europe/Moscow">Москва (UTC+3)</option>
                <option value="Europe/London">Лондон (UTC+0)</option>
                <option value="America/New_York">Нью-Йорк (UTC-5)</option>
              </select>
            </div>

            <button
              type="submit"
              :disabled="loading"
              class="w-full bg-blue-600 hover:bg-blue-700 disabled:bg-gray-400 text-white font-semibold py-2 px-4 rounded-md transition-colors"
            >
              {{ loading ? 'Сохранение...' : 'Сохранить изменения' }}
            </button>
          </form>
        </div>

        <!-- Безопасность -->
        <div class="bg-white rounded-lg shadow-lg p-6">
          <h2 class="text-xl font-semibold mb-6">Безопасность</h2>
          
          <div class="space-y-6">
            <!-- Смена пароля -->
            <div>
              <h3 class="text-lg font-medium mb-3">Смена пароля</h3>
              <form @submit.prevent="changePassword" class="space-y-3">
                <input
                  v-model="passwordForm.currentPassword"
                  type="password"
                  placeholder="Текущий пароль"
                  required
                  class="w-full px-3 py-2 border border-gray-300 rounded-md"
                />
                <input
                  v-model="passwordForm.newPassword"
                  type="password"
                  placeholder="Новый пароль"
                  required
                  class="w-full px-3 py-2 border border-gray-300 rounded-md"
                />
                <input
                  v-model="passwordForm.confirmPassword"
                  type="password"
                  placeholder="Подтвердите новый пароль"
                  required
                  class="w-full px-3 py-2 border border-gray-300 rounded-md"
                />
                <button
                  type="submit"
                  :disabled="passwordLoading"
                  class="w-full bg-green-600 hover:bg-green-700 disabled:bg-gray-400 text-white font-semibold py-2 px-4 rounded-md transition-colors"
                >
                  {{ passwordLoading ? 'Изменение...' : 'Изменить пароль' }}
                </button>
              </form>
            </div>

            <!-- Двухфакторная аутентификация -->
            <div>
              <h3 class="text-lg font-medium mb-3">Двухфакторная аутентификация</h3>
              <div class="flex items-center justify-between">
                <div>
                  <p class="text-sm text-gray-600">
                    {{ twoFactorEnabled ? 'Включена' : 'Отключена' }}
                  </p>
                  <p class="text-xs text-gray-500">
                    Дополнительный уровень защиты вашего аккаунта
                  </p>
                </div>
                <button
                  @click="toggleTwoFactor"
                  :class="twoFactorEnabled ? 'bg-red-600 hover:bg-red-700' : 'bg-blue-600 hover:bg-blue-700'"
                  class="text-white font-semibold py-2 px-4 rounded-md transition-colors"
                >
                  {{ twoFactorEnabled ? 'Отключить' : 'Включить' }}
                </button>
              </div>
            </div>

            <!-- Уведомления -->
            <div>
              <h3 class="text-lg font-medium mb-3">Уведомления</h3>
              <div class="space-y-3">
                <label class="flex items-center">
                  <input
                    v-model="notifications.email"
                    type="checkbox"
                    class="mr-2"
                  />
                  <span class="text-sm">Email уведомления</span>
                </label>
                <label class="flex items-center">
                  <input
                    v-model="notifications.push"
                    type="checkbox"
                    class="mr-2"
                  />
                  <span class="text-sm">Push уведомления</span>
                </label>
                <label class="flex items-center">
                  <input
                    v-model="notifications.sms"
                    type="checkbox"
                    class="mr-2"
                  />
                  <span class="text-sm">SMS уведомления</span>
                </label>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Статистика -->
      <div class="mt-8 bg-white rounded-lg shadow-lg p-6">
        <h2 class="text-xl font-semibold mb-6">Статистика аккаунта</h2>
        
        <div class="grid md:grid-cols-4 gap-6">
          <div class="text-center">
            <div class="text-2xl font-bold text-blue-600">{{ stats.totalTransactions }}</div>
            <div class="text-sm text-gray-600">Всего транзакций</div>
          </div>
          <div class="text-center">
            <div class="text-2xl font-bold text-green-600">{{ stats.totalIncome }}</div>
            <div class="text-sm text-gray-600">Общий доход</div>
          </div>
          <div class="text-center">
            <div class="text-2xl font-bold text-red-600">{{ stats.totalExpenses }}</div>
            <div class="text-sm text-gray-600">Общие расходы</div>
          </div>
          <div class="text-center">
            <div class="text-2xl font-bold text-purple-600">{{ stats.activeEnvelopes }}</div>
            <div class="text-sm text-gray-600">Активных конвертов</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'

const loading = ref(false)
const passwordLoading = ref(false)
const twoFactorEnabled = ref(false)

const profileForm = reactive({
  email: 'user@example.com',
  name: 'Пользователь',
  currency: 'RUB',
  timezone: 'Europe/Moscow'
})

const passwordForm = reactive({
  currentPassword: '',
  newPassword: '',
  confirmPassword: ''
})

const notifications = reactive({
  email: true,
  push: true,
  sms: false
})

const stats = reactive({
  totalTransactions: 156,
  totalIncome: '₽450,000',
  totalExpenses: '₽320,000',
  activeEnvelopes: 8
})

const updateProfile = async () => {
  loading.value = true
  try {
    // Здесь будет API вызов для обновления профиля
    console.log('Обновление профиля:', profileForm)
    await new Promise(resolve => setTimeout(resolve, 1000)) // Имитация API
    alert('Профиль успешно обновлен!')
  } catch (error) {
    console.error('Ошибка обновления профиля:', error)
    alert('Ошибка при обновлении профиля')
  } finally {
    loading.value = false
  }
}

const changePassword = async () => {
  if (passwordForm.newPassword !== passwordForm.confirmPassword) {
    alert('Пароли не совпадают')
    return
  }

  passwordLoading.value = true
  try {
    // Здесь будет API вызов для смены пароля
    console.log('Смена пароля:', passwordForm)
    await new Promise(resolve => setTimeout(resolve, 1000)) // Имитация API
    alert('Пароль успешно изменен!')
    passwordForm.currentPassword = ''
    passwordForm.newPassword = ''
    passwordForm.confirmPassword = ''
  } catch (error) {
    console.error('Ошибка смены пароля:', error)
    alert('Ошибка при смене пароля')
  } finally {
    passwordLoading.value = false
  }
}

const toggleTwoFactor = async () => {
  try {
    // Здесь будет API вызов для включения/отключения 2FA
    twoFactorEnabled.value = !twoFactorEnabled.value
    console.log('2FA:', twoFactorEnabled.value ? 'включена' : 'отключена')
    alert(`Двухфакторная аутентификация ${twoFactorEnabled.value ? 'включена' : 'отключена'}`)
  } catch (error) {
    console.error('Ошибка настройки 2FA:', error)
    alert('Ошибка при настройке двухфакторной аутентификации')
  }
}
</script>
