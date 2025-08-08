<template>
  <div class="container mx-auto px-4 py-8">
    <div class="max-w-4xl mx-auto">
      <h1 class="text-3xl font-bold text-gray-900 mb-8">Настройки</h1>

      <div class="grid md:grid-cols-2 gap-8">
        <!-- Основные настройки -->
        <div class="bg-white rounded-lg shadow-lg p-6">
          <h2 class="text-xl font-semibold mb-6">Основные настройки</h2>
          
          <div class="space-y-6">
            <!-- Язык -->
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">Язык</label>
              <select v-model="settings.language" class="w-full px-3 py-2 border border-gray-300 rounded-md">
                <option value="ru">Русский</option>
                <option value="en">English</option>
                <option value="de">Deutsch</option>
              </select>
            </div>

            <!-- Тема -->
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">Тема</label>
              <select v-model="settings.theme" class="w-full px-3 py-2 border border-gray-300 rounded-md">
                <option value="light">Светлая</option>
                <option value="dark">Темная</option>
                <option value="auto">Автоматически</option>
              </select>
            </div>

            <!-- Валюта по умолчанию -->
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">Валюта по умолчанию</label>
              <select v-model="settings.defaultCurrency" class="w-full px-3 py-2 border border-gray-300 rounded-md">
                <option value="RUB">Российский рубль (₽)</option>
                <option value="USD">Доллар США ($)</option>
                <option value="EUR">Евро (€)</option>
                <option value="GBP">Фунт стерлингов (£)</option>
              </select>
            </div>

            <!-- Формат даты -->
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">Формат даты</label>
              <select v-model="settings.dateFormat" class="w-full px-3 py-2 border border-gray-300 rounded-md">
                <option value="DD.MM.YYYY">DD.MM.YYYY</option>
                <option value="MM/DD/YYYY">MM/DD/YYYY</option>
                <option value="YYYY-MM-DD">YYYY-MM-DD</option>
              </select>
            </div>
          </div>
        </div>

        <!-- Настройки уведомлений -->
        <div class="bg-white rounded-lg shadow-lg p-6">
          <h2 class="text-xl font-semibold mb-6">Уведомления</h2>
          
          <div class="space-y-4">
            <label class="flex items-center">
              <input
                v-model="notifications.enabled"
                type="checkbox"
                class="mr-3"
              />
              <span class="text-sm font-medium">Включить уведомления</span>
            </label>

            <label class="flex items-center">
              <input
                v-model="notifications.budgetAlerts"
                type="checkbox"
                class="mr-3"
              />
              <span class="text-sm">Предупреждения о превышении бюджета</span>
            </label>

            <label class="flex items-center">
              <input
                v-model="notifications.weeklyReports"
                type="checkbox"
                class="mr-3"
              />
              <span class="text-sm">Еженедельные отчеты</span>
            </label>

            <label class="flex items-center">
              <input
                v-model="notifications.monthlyReports"
                type="checkbox"
                class="mr-3"
              />
              <span class="text-sm">Ежемесячные отчеты</span>
            </label>

            <label class="flex items-center">
              <input
                v-model="notifications.achievements"
                type="checkbox"
                class="mr-3"
              />
              <span class="text-sm">Уведомления о достижениях</span>
            </label>

            <div class="pt-4">
              <label class="block text-sm font-medium text-gray-700 mb-2">Время уведомлений</label>
              <input
                v-model="notifications.time"
                type="time"
                class="w-full px-3 py-2 border border-gray-300 rounded-md"
              />
            </div>
          </div>
        </div>
      </div>

      <!-- Настройки конфиденциальности -->
      <div class="mt-8 bg-white rounded-lg shadow-lg p-6">
        <h2 class="text-xl font-semibold mb-6">Конфиденциальность</h2>
        
        <div class="space-y-4">
          <label class="flex items-center">
            <input
              v-model="privacy.analytics"
              type="checkbox"
              class="mr-3"
            />
            <span class="text-sm">Разрешить сбор аналитических данных</span>
          </label>

          <label class="flex items-center">
            <input
              v-model="privacy.marketing"
              type="checkbox"
              class="mr-3"
            />
            <span class="text-sm">Получать маркетинговые материалы</span>
          </label>

          <label class="flex items-center">
            <input
              v-model="privacy.dataSharing"
              type="checkbox"
              class="mr-3"
            />
            <span class="text-sm">Разрешить обмен данными с партнерами</span>
          </label>
        </div>
      </div>

      <!-- Экспорт данных -->
      <div class="mt-8 bg-white rounded-lg shadow-lg p-6">
        <h2 class="text-xl font-semibold mb-6">Экспорт данных</h2>
        
        <div class="space-y-4">
          <p class="text-sm text-gray-600">
            Вы можете экспортировать все ваши данные в различных форматах
          </p>
          
          <div class="flex space-x-4">
            <button
              @click="exportData('json')"
              class="bg-blue-600 hover:bg-blue-700 text-white font-semibold py-2 px-4 rounded-md"
            >
              Экспорт в JSON
            </button>
            <button
              @click="exportData('csv')"
              class="bg-green-600 hover:bg-green-700 text-white font-semibold py-2 px-4 rounded-md"
            >
              Экспорт в CSV
            </button>
            <button
              @click="exportData('pdf')"
              class="bg-red-600 hover:bg-red-700 text-white font-semibold py-2 px-4 rounded-md"
            >
              Экспорт в PDF
            </button>
          </div>
        </div>
      </div>

      <!-- Опасная зона -->
      <div class="mt-8 bg-red-50 rounded-lg border border-red-200 p-6">
        <h2 class="text-xl font-semibold mb-6 text-red-800">Опасная зона</h2>
        
        <div class="space-y-4">
          <div>
            <h3 class="text-lg font-medium text-red-800 mb-2">Удаление аккаунта</h3>
            <p class="text-sm text-red-600 mb-4">
              Это действие необратимо. Все ваши данные будут удалены навсегда.
            </p>
            <button
              @click="deleteAccount"
              class="bg-red-600 hover:bg-red-700 text-white font-semibold py-2 px-4 rounded-md"
            >
              Удалить аккаунт
            </button>
          </div>
        </div>
      </div>

      <!-- Кнопки сохранения -->
      <div class="mt-8 flex justify-end space-x-4">
        <button
          @click="resetSettings"
          class="bg-gray-300 hover:bg-gray-400 text-gray-700 font-semibold py-2 px-4 rounded-md"
        >
          Сбросить настройки
        </button>
        <button
          @click="saveSettings"
          :disabled="saving"
          class="bg-blue-600 hover:bg-blue-700 disabled:bg-gray-400 text-white font-semibold py-2 px-4 rounded-md"
        >
          {{ saving ? 'Сохранение...' : 'Сохранить настройки' }}
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'

const saving = ref(false)

const settings = reactive({
  language: 'ru',
  theme: 'light',
  defaultCurrency: 'RUB',
  dateFormat: 'DD.MM.YYYY'
})

const notifications = reactive({
  enabled: true,
  budgetAlerts: true,
  weeklyReports: true,
  monthlyReports: false,
  achievements: true,
  time: '09:00'
})

const privacy = reactive({
  analytics: true,
  marketing: false,
  dataSharing: false
})

const saveSettings = async () => {
  saving.value = true
  try {
    // Здесь будет API вызов для сохранения настроек
    console.log('Сохранение настроек:', { settings, notifications, privacy })
    await new Promise(resolve => setTimeout(resolve, 1000)) // Имитация API
    alert('Настройки успешно сохранены!')
  } catch (error) {
    console.error('Ошибка сохранения настроек:', error)
    alert('Ошибка при сохранении настроек')
  } finally {
    saving.value = false
  }
}

const resetSettings = () => {
  if (confirm('Вы уверены, что хотите сбросить все настройки к значениям по умолчанию?')) {
    // Сброс настроек к значениям по умолчанию
    Object.assign(settings, {
      language: 'ru',
      theme: 'light',
      defaultCurrency: 'RUB',
      dateFormat: 'DD.MM.YYYY'
    })
    
    Object.assign(notifications, {
      enabled: true,
      budgetAlerts: true,
      weeklyReports: true,
      monthlyReports: false,
      achievements: true,
      time: '09:00'
    })
    
    Object.assign(privacy, {
      analytics: true,
      marketing: false,
      dataSharing: false
    })
    
    alert('Настройки сброшены к значениям по умолчанию')
  }
}

const exportData = (format: string) => {
  console.log(`Экспорт данных в формате ${format}`)
  alert(`Экспорт данных в формате ${format.toUpperCase()} начат. Файл будет загружен автоматически.`)
}

const deleteAccount = () => {
  if (confirm('Вы уверены, что хотите удалить свой аккаунт? Это действие необратимо.')) {
    if (confirm('Это действие удалит все ваши данные навсегда. Вы действительно уверены?')) {
      console.log('Удаление аккаунта')
      alert('Запрос на удаление аккаунта отправлен. Мы свяжемся с вами для подтверждения.')
    }
  }
}
</script>
