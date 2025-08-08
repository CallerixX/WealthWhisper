<template>
  <div class="container mx-auto px-4 py-8">
    <div class="flex justify-between items-center mb-8">
      <h1 class="text-3xl font-bold text-gray-900">Smart Envelopes</h1>
      <button
        @click="showCreateModal = true"
        class="bg-blue-600 hover:bg-blue-700 text-white font-semibold py-2 px-4 rounded-lg"
      >
        Создать конверт
      </button>
    </div>

    <div class="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div
        v-for="envelope in envelopes"
        :key="envelope.id"
        class="bg-white rounded-lg shadow-lg p-6"
      >
        <div class="flex justify-between items-start mb-4">
          <h3 class="text-xl font-semibold">{{ envelope.name }}</h3>
          <div
            class="w-4 h-4 rounded-full"
            :style="{ backgroundColor: envelope.color }"
          ></div>
        </div>

        <p class="text-gray-600 mb-4">{{ envelope.description }}</p>

        <div class="space-y-3">
          <div class="flex justify-between">
            <span class="text-gray-600">Бюджет:</span>
            <span class="font-semibold">{{ formatCurrency(envelope.budget_amount) }}</span>
          </div>
          <div class="flex justify-between">
            <span class="text-gray-600">Потрачено:</span>
            <span class="font-semibold">{{ formatCurrency(envelope.spent_amount) }}</span>
          </div>
          <div class="flex justify-between">
            <span class="text-gray-600">Осталось:</span>
            <span class="font-semibold">{{ formatCurrency(envelope.budget_amount - envelope.spent_amount) }}</span>
          </div>
        </div>

        <div class="mt-4">
          <div class="w-full bg-gray-200 rounded-full h-2">
            <div
              class="bg-blue-600 h-2 rounded-full"
              :style="{ width: `${Math.min((envelope.spent_amount / envelope.budget_amount) * 100, 100)}%` }"
            ></div>
          </div>
        </div>

        <div class="mt-4 flex space-x-2">
          <button
            @click="editEnvelope(envelope)"
            class="text-blue-600 hover:text-blue-700 text-sm font-medium"
          >
            Редактировать
          </button>
          <button
            @click="deleteEnvelope(envelope.id)"
            class="text-red-600 hover:text-red-700 text-sm font-medium"
          >
            Удалить
          </button>
        </div>
      </div>
    </div>

    <!-- Модальное окно создания/редактирования -->
    <div
      v-if="showCreateModal"
      class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50"
    >
      <div class="bg-white rounded-lg p-6 w-full max-w-md">
        <h2 class="text-xl font-semibold mb-4">
          {{ editingEnvelope ? 'Редактировать конверт' : 'Создать конверт' }}
        </h2>

        <form @submit.prevent="saveEnvelope" class="space-y-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Название</label>
            <input
              v-model="envelopeForm.name"
              type="text"
              required
              class="w-full px-3 py-2 border border-gray-300 rounded-md"
            />
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Описание</label>
            <textarea
              v-model="envelopeForm.description"
              class="w-full px-3 py-2 border border-gray-300 rounded-md"
              rows="3"
            ></textarea>
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Бюджет</label>
            <input
              v-model="envelopeForm.budget_amount"
              type="number"
              required
              min="0"
              step="0.01"
              class="w-full px-3 py-2 border border-gray-300 rounded-md"
            />
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Цвет</label>
            <input
              v-model="envelopeForm.color"
              type="color"
              class="w-full h-10 border border-gray-300 rounded-md"
            />
          </div>

          <div class="flex space-x-3">
            <button
              type="submit"
              class="flex-1 bg-blue-600 hover:bg-blue-700 text-white font-semibold py-2 px-4 rounded-md"
            >
              {{ editingEnvelope ? 'Сохранить' : 'Создать' }}
            </button>
            <button
              type="button"
              @click="closeModal"
              class="flex-1 bg-gray-300 hover:bg-gray-400 text-gray-700 font-semibold py-2 px-4 rounded-md"
            >
              Отмена
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import type { Envelope } from '@/types'

const envelopes = ref<Envelope[]>([
  {
    id: 1,
    user_id: 1,
    name: 'Продукты',
    description: 'Ежедневные покупки продуктов',
    budget_amount: 15000,
    spent_amount: 8500,
    notification_threshold: 80,
    notifications_enabled: true,
    is_active: true,
    color: '#3B82F6',
    created_at: '2024-01-01T00:00:00Z'
  },
  {
    id: 2,
    user_id: 1,
    name: 'Развлечения',
    description: 'Кино, рестораны, хобби',
    budget_amount: 8000,
    spent_amount: 3200,
    notification_threshold: 80,
    notifications_enabled: true,
    is_active: true,
    color: '#10B981',
    created_at: '2024-01-01T00:00:00Z'
  }
])

const showCreateModal = ref(false)
const editingEnvelope = ref<Envelope | null>(null)

const envelopeForm = reactive({
  name: '',
  description: '',
  budget_amount: 0,
  color: '#3B82F6'
})

const formatCurrency = (amount: number): string => {
  return new Intl.NumberFormat('ru-RU', {
    style: 'currency',
    currency: 'RUB'
  }).format(amount)
}

const editEnvelope = (envelope: Envelope) => {
  editingEnvelope.value = envelope
  envelopeForm.name = envelope.name
  envelopeForm.description = envelope.description || ''
  envelopeForm.budget_amount = envelope.budget_amount
  envelopeForm.color = envelope.color
  showCreateModal.value = true
}

const saveEnvelope = () => {
  if (editingEnvelope.value) {
    // Обновление существующего конверта
    const index = envelopes.value.findIndex(e => e.id === editingEnvelope.value!.id)
    if (index !== -1) {
      envelopes.value[index] = {
        ...envelopes.value[index],
        name: envelopeForm.name,
        description: envelopeForm.description,
        budget_amount: envelopeForm.budget_amount,
        color: envelopeForm.color
      }
    }
  } else {
    // Создание нового конверта
    const newEnvelope: Envelope = {
      id: Date.now(),
      user_id: 1,
      name: envelopeForm.name,
      description: envelopeForm.description,
      budget_amount: envelopeForm.budget_amount,
      spent_amount: 0,
      notification_threshold: 80,
      notifications_enabled: true,
      is_active: true,
      color: envelopeForm.color,
      created_at: new Date().toISOString()
    }
    envelopes.value.push(newEnvelope)
  }
  
  closeModal()
}

const deleteEnvelope = (id: number) => {
  if (confirm('Вы уверены, что хотите удалить этот конверт?')) {
    envelopes.value = envelopes.value.filter(e => e.id !== id)
  }
}

const closeModal = () => {
  showCreateModal.value = false
  editingEnvelope.value = null
  envelopeForm.name = ''
  envelopeForm.description = ''
  envelopeForm.budget_amount = 0
  envelopeForm.color = '#3B82F6'
}
</script>
