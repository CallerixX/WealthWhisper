import axios from 'axios'
import { useAuthStore } from '@/stores/auth'

// Создание экземпляра axios
export const api = axios.create({
  baseURL: '/api/v1',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Интерцептор для добавления токена к запросам
api.interceptors.request.use(
  (config) => {
    const authStore = useAuthStore()
    if (authStore.token) {
      config.headers.Authorization = `Bearer ${authStore.token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Интерцептор для обработки ответов
api.interceptors.response.use(
  (response) => {
    return response
  },
  async (error) => {
    const authStore = useAuthStore()
    
    // Если токен истек, попытка обновления
    if (error.response?.status === 401 && authStore.refreshToken) {
      try {
        // Здесь должна быть логика обновления токена
        // Для упрощения просто выходим из системы
        authStore.logout()
      } catch (refreshError) {
        authStore.logout()
      }
    }
    
    return Promise.reject(error)
  }
)

export default api 