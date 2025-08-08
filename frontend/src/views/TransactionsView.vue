<template>
  <div class="container mx-auto px-4 py-8">
    <div class="flex justify-between items-center mb-8">
      <h1 class="text-3xl font-bold text-gray-900">Транзакции</h1>
      <button
        @click="showCreateModal = true"
        class="bg-blue-600 hover:bg-blue-700 text-white font-semibold py-2 px-4 rounded-lg"
      >
        Добавить транзакцию
      </button>
    </div>

    <!-- Фильтры -->
    <div class="bg-white rounded-lg shadow-lg p-6 mb-8">
      <div class="grid md:grid-cols-4 gap-4">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">Период</label>
          <select v-model="filters.period" class="w-full px-3 py-2 border border-gray-300 rounded-md">
            <option value="all">Все время</option>
            <option value="month">Этот месяц</option>
            <option value="week">Эта неделя</option>
            <option value="today">Сегодня</option>
          </select>
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">Конверт</label>
          <select v-model="filters.envelope" class="w-full px-3 py-2 border border-gray-300 rounded-md">
            <option value="all">Все конверты</option>
            <option v-for="envelope in envelopes" :key="envelope.id" :value="envelope.id">
              {{ envelope.name }}
            </option>
          </select>
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">Тип</label>
          <select v-model="filters.type" class="w-full px-3 py-2 border border-gray-300 rounded-md">
            <option value="all">Все</option>
            <option value="income">Доход</option>
            <option value="expense">Расход</option>
          </select>
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">Сумма</label>
          <input
            v-model="filters.amount"
            type="number"
            placeholder="Мин. сумма"
            class="w-full px-3 py-2 border border-gray-300 rounded-md"
          />
        </div>
      </div>
    </div>

    <!-- Список транзакций -->
    <div class="bg-white rounded-lg shadow-lg overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full">
          <thead class="bg-gray-50">
            <tr>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Дата
              </th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Описание
              </th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Конверт
              </th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Сумма
              </th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Действия
              </th>
            </tr>
          </thead>
          <tbody class="bg-white divide-y divide-gray-200">
            <tr v-for="transaction in filteredTransactions" :key="transaction.id">
              <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                {{ formatDate(transaction.created_at) }}
              </td>
              <td class="px-6 py-4 text-sm text-gray-900">
                {{ transaction.description }}
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span
                  class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium"
                  :style="{ backgroundColor: getEnvelopeColor(transaction.envelope_id) + '20', color: getEnvelopeColor(transaction.envelope_id) }"
                >
                  {{ getEnvelopeName(transaction.envelope_id) }}
                </span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap text-sm">
                <span :class="transaction.amount > 0 ? 'text-green-600' : 'text-red-600'">
                  {{ formatCurrency(transaction.amount) }}
                </span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap text-sm font-medium">
                <button
                  @click="editTransaction(transaction)"
                  class="text-blue-600 hover:text-blue-900 mr-3"
                >
                  Редактировать
                </button>
                <button
                  @click="deleteTransaction(transaction.id)"
                  class="text-red-600 hover:text-red-900"
                >
                  Удалить
                </button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- Модальное окно создания/редактирования -->
    <div
      v-if="showCreateModal"
      class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50"
    >
      <div class="bg-white rounded-lg p-6 w-full max-w-md">
        <h2 class="text-xl font-semibold mb-4">
          {{ editingTransaction ? 'Редактировать транзакцию' : 'Добавить транзакцию' }}
        </h2>

        <form @submit.prevent="saveTransaction" class="space-y-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Описание</label>
            <input
              v-model="transactionForm.description"
              type="text"
              required
              class="w-full px-3 py-2 border border-gray-300 rounded-md"
            />
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Сумма</label>
            <input
              v-model="transactionForm.amount"
              type="number"
              required
              step="0.01"
              class="w-full px-3 py-2 border border-gray-300 rounded-md"
            />
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Конверт</label>
            <select
              v-model="transactionForm.envelope_id"
              required
              class="w-full px-3 py-2 border border-gray-300 rounded-md"
            >
              <option value="">Выберите конверт</option>
              <option v-for="envelope in envelopes" :key="envelope.id" :value="envelope.id">
                {{ envelope.name }}
              </option>
            </select>
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Дата</label>
            <input
              v-model="transactionForm.created_at"
              type="datetime-local"
              required
              class="w-full px-3 py-2 border border-gray-300 rounded-md"
            />
          </div>

          <div class="flex space-x-3">
            <button
              type="submit"
              class="flex-1 bg-blue-600 hover:bg-blue-700 text-white font-semibold py-2 px-4 rounded-md"
            >
              {{ editingTransaction ? 'Сохранить' : 'Добавить' }}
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
import { ref, reactive, computed } from 'vue'
import type { Transaction, Envelope } from '@/types'

const transactions = ref<Transaction[]>([
  {
    id: 1,
    user_id: 1,
    envelope_id: 1,
    amount: -2500,
    description: 'Покупка продуктов',
    transaction_type: 'expense',
    status: 'confirmed',
    is_from_screenshot: false,
    transaction_date: '2024-01-15T10:30:00Z',
    created_at: '2024-01-15T10:30:00Z',
    updated_at: '2024-01-15T10:30:00Z'
  },
  {
    id: 2,
    user_id: 1,
    envelope_id: 2,
    amount: -1500,
    description: 'Кинотеатр',
    transaction_type: 'expense',
    status: 'confirmed',
    is_from_screenshot: false,
    transaction_date: '2024-01-14T19:00:00Z',
    created_at: '2024-01-14T19:00:00Z',
    updated_at: '2024-01-14T19:00:00Z'
  },
  {
    id: 3,
    user_id: 1,
    envelope_id: 1,
    amount: 50000,
    description: 'Зарплата',
    transaction_type: 'income',
    status: 'confirmed',
    is_from_screenshot: false,
    transaction_date: '2024-01-10T09:00:00Z',
    created_at: '2024-01-10T09:00:00Z',
    updated_at: '2024-01-10T09:00:00Z'
  }
])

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
const editingTransaction = ref<Transaction | null>(null)

const filters = reactive({
  period: 'all',
  envelope: 'all',
  type: 'all',
  amount: ''
})

const transactionForm = reactive({
  description: '',
  amount: 0,
  envelope_id: '',
  created_at: new Date().toISOString().slice(0, 16)
})

const filteredTransactions = computed(() => {
  let filtered = transactions.value

  // Фильтр по периоду
  if (filters.period !== 'all') {
    const now = new Date()
    const startDate = new Date()
    
    switch (filters.period) {
      case 'month':
        startDate.setMonth(now.getMonth(), 1)
        break
      case 'week':
        startDate.setDate(now.getDate() - now.getDay())
        break
      case 'today':
        startDate.setHours(0, 0, 0, 0)
        break
    }
    
    filtered = filtered.filter(t => new Date(t.created_at) >= startDate)
  }

  // Фильтр по конверту
  if (filters.envelope !== 'all') {
    filtered = filtered.filter(t => t.envelope_id === parseInt(filters.envelope))
  }

  // Фильтр по типу
  if (filters.type !== 'all') {
    filtered = filtered.filter(t => 
      filters.type === 'income' ? t.amount > 0 : t.amount < 0
    )
  }

  // Фильтр по сумме
  if (filters.amount) {
    const minAmount = parseFloat(filters.amount)
    filtered = filtered.filter(t => Math.abs(t.amount) >= minAmount)
  }

  return filtered.sort((a, b) => new Date(b.created_at).getTime() - new Date(a.created_at).getTime())
})

const formatCurrency = (amount: number): string => {
  return new Intl.NumberFormat('ru-RU', {
    style: 'currency',
    currency: 'RUB'
  }).format(amount)
}

const formatDate = (dateString: string): string => {
  return new Date(dateString).toLocaleDateString('ru-RU', {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  })
}

const getEnvelopeName = (envelopeId: number | undefined): string => {
  if (!envelopeId) return 'Без конверта'
  const envelope = envelopes.value.find(e => e.id === envelopeId)
  return envelope ? envelope.name : 'Неизвестно'
}

const getEnvelopeColor = (envelopeId: number | undefined): string => {
  if (!envelopeId) return '#6B7280'
  const envelope = envelopes.value.find(e => e.id === envelopeId)
  return envelope ? envelope.color : '#6B7280'
}

const editTransaction = (transaction: Transaction) => {
  editingTransaction.value = transaction
  transactionForm.description = transaction.description
  transactionForm.amount = transaction.amount
  transactionForm.envelope_id = transaction.envelope_id?.toString() || ''
  transactionForm.created_at = new Date(transaction.created_at).toISOString().slice(0, 16)
  showCreateModal.value = true
}

const saveTransaction = () => {
  if (editingTransaction.value) {
    // Обновление существующей транзакции
    const index = transactions.value.findIndex(t => t.id === editingTransaction.value!.id)
    if (index !== -1) {
      transactions.value[index] = {
        ...transactions.value[index],
        description: transactionForm.description,
        amount: transactionForm.amount,
        envelope_id: transactionForm.envelope_id ? parseInt(transactionForm.envelope_id) : undefined,
        created_at: new Date(transactionForm.created_at).toISOString(),
        updated_at: new Date().toISOString()
      }
    }
  } else {
    // Создание новой транзакции
    const newTransaction: Transaction = {
      id: Date.now(),
      user_id: 1,
      envelope_id: transactionForm.envelope_id ? parseInt(transactionForm.envelope_id) : undefined,
      amount: transactionForm.amount,
      description: transactionForm.description,
      transaction_type: transactionForm.amount > 0 ? 'income' : 'expense',
      status: 'confirmed',
      is_from_screenshot: false,
      transaction_date: new Date(transactionForm.created_at).toISOString(),
      created_at: new Date(transactionForm.created_at).toISOString(),
      updated_at: new Date().toISOString()
    }
    transactions.value.push(newTransaction)
  }
  
  closeModal()
}

const deleteTransaction = (id: number) => {
  if (confirm('Вы уверены, что хотите удалить эту транзакцию?')) {
    transactions.value = transactions.value.filter(t => t.id !== id)
  }
}

const closeModal = () => {
  showCreateModal.value = false
  editingTransaction.value = null
  transactionForm.description = ''
  transactionForm.amount = 0
  transactionForm.envelope_id = ''
  transactionForm.created_at = new Date().toISOString().slice(0, 16)
}
</script>
