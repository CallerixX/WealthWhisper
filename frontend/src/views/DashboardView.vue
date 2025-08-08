<template>
  <div class="min-h-screen bg-background">
    <!-- Header -->
    <div class="border-b border-border bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/60">
      <div class="flex h-16 items-center justify-between px-6">
        <div class="flex items-center gap-3">
          <div class="w-8 h-8 bg-gradient-primary rounded-lg flex items-center justify-center">
            <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 10h18M7 15h1m4 0h1m-7 4h12a3 3 0 003-3V8a3 3 0 00-3-3H6a3 3 0 00-3 3v8a3 3 0 003 3z"></path>
            </svg>
          </div>
          <span class="text-xl font-bold gradient-text">
            WealthWhisper
          </span>
        </div>
        
        <div class="flex items-center gap-4">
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
        </div>
      </div>
    </div>

    <div class="flex h-[calc(100vh-4rem)]">
      <!-- Main Content -->
      <main class="flex-1 overflow-auto">
        <div class="p-6 space-y-6">
          <div class="flex items-center justify-between">
            <div>
              <h1 class="text-3xl font-bold">Добро пожаловать!</h1>
              <p class="text-muted-foreground">Управляйте своими финансами эффективно</p>
            </div>
            <button class="btn-primary">
              <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6v6m0 0v6m0-6h6m-6 0H6"></path>
              </svg>
              Добавить транзакцию
            </button>
          </div>

          <!-- Stats Grid -->
          <div class="grid gap-6 md:grid-cols-2 lg:grid-cols-4">
            <div class="card p-6">
              <div class="flex items-center justify-between">
                <div>
                  <p class="text-sm font-medium text-muted-foreground">Общий баланс</p>
                  <p class="text-2xl font-bold">₽127,340</p>
                  <p class="text-xs text-success">+12.5% с прошлого месяца</p>
                </div>
                <div class="w-8 h-8 bg-gradient-primary rounded-lg flex items-center justify-center">
                  <svg class="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 10h18M7 15h1m4 0h1m-7 4h12a3 3 0 003-3V8a3 3 0 00-3-3H6a3 3 0 00-3 3v8a3 3 0 003 3z"></path>
                  </svg>
                </div>
              </div>
            </div>

            <div class="card p-6">
              <div class="flex items-center justify-between">
                <div>
                  <p class="text-sm font-medium text-muted-foreground">Расходы за месяц</p>
                  <p class="text-2xl font-bold">₽45,280</p>
                  <p class="text-xs text-destructive">-8.2% с прошлого месяца</p>
                </div>
                <div class="w-8 h-8 bg-gradient-accent rounded-lg flex items-center justify-center">
                  <svg class="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 11V7a4 4 0 00-8 0v4M5 9h14l1 12H4L5 9z"></path>
                  </svg>
                </div>
              </div>
            </div>

            <div class="card p-6">
              <div class="flex items-center justify-between">
                <div>
                  <p class="text-sm font-medium text-muted-foreground">Сбережения</p>
                  <p class="text-2xl font-bold">₽82,060</p>
                  <p class="text-xs text-success">+15.3% с прошлого месяца</p>
                </div>
                <div class="w-8 h-8 bg-gradient-primary rounded-lg flex items-center justify-center">
                  <svg class="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6"></path>
                  </svg>
                </div>
              </div>
            </div>

            <div class="card p-6">
              <div class="flex items-center justify-between">
                <div>
                  <p class="text-sm font-medium text-muted-foreground">Достигнуто целей</p>
                  <p class="text-2xl font-bold">3 из 5</p>
                  <p class="text-xs text-success">+1 цель</p>
                </div>
                <div class="w-8 h-8 bg-gradient-accent rounded-lg flex items-center justify-center">
                  <svg class="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path>
                  </svg>
                </div>
              </div>
            </div>
          </div>

          <!-- Tabs -->
          <div class="space-y-6">
            <div class="flex space-x-1 bg-muted p-1 rounded-lg">
              <button 
                v-for="tab in tabs" 
                :key="tab.id"
                @click="activeTab = tab.id"
                :class="[
                  'flex-1 px-4 py-2 rounded-md text-sm font-medium transition-colors',
                  activeTab === tab.id 
                    ? 'bg-background text-foreground shadow-sm' 
                    : 'text-muted-foreground hover:text-foreground'
                ]"
              >
                {{ tab.name }}
              </button>
            </div>

            <!-- Tab Content -->
            <div class="space-y-6">
              <!-- Overview Tab -->
              <div v-if="activeTab === 'overview'" class="space-y-6">
                <!-- Recent Activity -->
                <div class="card">
                  <div class="p-6">
                    <h3 class="text-lg font-semibold mb-4">Последние транзакции</h3>
                    <div class="space-y-4">
                      <div v-for="transaction in recentTransactions" :key="transaction.id" class="flex items-center justify-between">
                        <div class="flex items-center space-x-3">
                          <div class="w-10 h-10 bg-muted rounded-lg flex items-center justify-center">
                            <svg class="w-5 h-5 text-muted-foreground" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 11V7a4 4 0 00-8 0v4M5 9h14l1 12H4L5 9z"></path>
                            </svg>
                          </div>
                          <div>
                            <div class="font-medium">{{ transaction.name }}</div>
                            <div class="text-sm text-muted-foreground">{{ transaction.category }}</div>
                          </div>
                        </div>
                        <div class="text-right">
                          <div :class="[
                            'font-medium',
                            transaction.amount.startsWith('+') ? 'text-success' : 'text-foreground'
                          ]">
                            {{ transaction.amount }}
                          </div>
                          <div class="text-sm text-muted-foreground">{{ transaction.time }}</div>
                        </div>
                      </div>
                    </div>
                  </div>
                </div>

                <!-- Quick Actions -->
                <div class="grid md:grid-cols-3 gap-4">
                  <button class="card p-4 hover:shadow-elegant transition-all duration-200 text-left">
                    <div class="w-8 h-8 bg-gradient-primary rounded-lg flex items-center justify-center mb-3">
                      <svg class="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6v6m0 0v6m0-6h6m-6 0H6"></path>
                      </svg>
                    </div>
                    <h4 class="font-semibold mb-1">Добавить транзакцию</h4>
                    <p class="text-sm text-muted-foreground">Быстро добавьте новую транзакцию</p>
                  </button>

                  <button class="card p-4 hover:shadow-elegant transition-all duration-200 text-left">
                    <div class="w-8 h-8 bg-gradient-accent rounded-lg flex items-center justify-center mb-3">
                      <svg class="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 10h18M7 15h1m4 0h1m-7 4h12a3 3 0 003-3V8a3 3 0 00-3-3H6a3 3 0 00-3 3v8a3 3 0 003 3z"></path>
                      </svg>
                    </div>
                    <h4 class="font-semibold mb-1">Создать конверт</h4>
                    <p class="text-sm text-muted-foreground">Настройте новый бюджетный конверт</p>
                  </button>

                  <button class="card p-4 hover:shadow-elegant transition-all duration-200 text-left">
                    <div class="w-8 h-8 bg-gradient-primary rounded-lg flex items-center justify-center mb-3">
                      <svg class="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"></path>
                      </svg>
                    </div>
                    <h4 class="font-semibold mb-1">Посмотреть отчеты</h4>
                    <p class="text-sm text-muted-foreground">Детальная аналитика ваших финансов</p>
                  </button>
                </div>
              </div>

              <!-- Envelopes Tab -->
              <div v-if="activeTab === 'envelopes'" class="space-y-6">
                <div class="card">
                  <div class="p-6">
                    <h3 class="text-lg font-semibold mb-4">Бюджетные конверты</h3>
                    <p class="text-muted-foreground">Функция находится в разработке...</p>
                  </div>
                </div>
              </div>

              <!-- Transactions Tab -->
              <div v-if="activeTab === 'transactions'" class="space-y-6">
                <div class="card">
                  <div class="p-6">
                    <h3 class="text-lg font-semibold mb-4">Все транзакции</h3>
                    <p class="text-muted-foreground">Функция находится в разработке...</p>
                  </div>
                </div>
              </div>

              <!-- Goals Tab -->
              <div v-if="activeTab === 'goals'" class="space-y-6">
                <div class="card">
                  <div class="p-6">
                    <h3 class="text-lg font-semibold mb-4">Финансовые цели</h3>
                    <p class="text-muted-foreground">Функция находится в разработке...</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

const activeTab = ref('overview')

const tabs = [
  { id: 'overview', name: 'Обзор' },
  { id: 'envelopes', name: 'Конверты' },
  { id: 'transactions', name: 'Транзакции' },
  { id: 'goals', name: 'Цели' }
]

const recentTransactions = [
  { id: 1, name: 'Продукты', category: 'Еда', amount: '-₽2,340', time: '2 часа назад' },
  { id: 2, name: 'Зарплата', category: 'Доход', amount: '+₽85,000', time: '1 день назад' },
  { id: 3, name: 'Кофе', category: 'Развлечения', amount: '-₽450', time: '1 день назад' },
  { id: 4, name: 'Транспорт', category: 'Транспорт', amount: '-₽890', time: '2 дня назад' }
]
</script> 