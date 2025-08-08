import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { useToast } from 'vue-toastification'
import { api } from '@/services/api'
import type { User, LoginRequest, Token } from '@/types'

export const useAuthStore = defineStore('auth', () => {
  const toast = useToast()
  
  // Вспомогательная функция для безопасного получения значения из localStorage
  const getLocalStorageItem = (key: string): string | null => {
    const value = localStorage.getItem(key)
    return value === null ? null : value
  }
  
  // State
  const user = ref<User | null>(null)
  const token = ref<string | null>(getLocalStorageItem('access_token'))
  const refreshToken = ref<string | null>(getLocalStorageItem('refresh_token'))
  const isLoading = ref(false)

  // Getters
  const isAuthenticated = computed(() => !!token.value && !!user.value)
  const isTwoFactorEnabled = computed(() => user.value?.two_factor_enabled || false)

  // Actions
  const login = async (credentials: LoginRequest) => {
    try {
      isLoading.value = true
      
      const response = await api.post<Token>('/auth/login-with-2fa', credentials)
      const { access_token, refresh_token } = response.data
      
      // Сохранение токенов
      token.value = access_token
      refreshToken.value = refresh_token || null
      localStorage.setItem('access_token', access_token)
      localStorage.setItem('refresh_token', refresh_token || '')
      
      // Получение информации о пользователе
      await fetchUser()
      
      toast.success('Успешный вход в систему')
      return true
    } catch (error: any) {
      const message = error.response?.data?.detail || 'Ошибка входа'
      toast.error(message)
      return false
    } finally {
      isLoading.value = false
    }
  }

  const register = async (userData: {
    first_name: string
    last_name: string
    username: string
    email: string
    password: string
  }) => {
    try {
      isLoading.value = true
      
      const response = await api.post<Token>('/auth/register', userData)
      const { access_token, refresh_token } = response.data
      
      // Сохранение токенов
      token.value = access_token
      refreshToken.value = refresh_token || null
      localStorage.setItem('access_token', access_token)
      localStorage.setItem('refresh_token', refresh_token || '')
      
      // Получение информации о пользователе
      await fetchUser()
      
      toast.success('Аккаунт успешно создан')
      return true
    } catch (error: any) {
      const message = error.response?.data?.detail || 'Ошибка регистрации'
      toast.error(message)
      throw error
    } finally {
      isLoading.value = false
    }
  }

  const logout = () => {
    user.value = null
    token.value = null
    refreshToken.value = null
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
    toast.success('Вы вышли из системы')
  }

  const fetchUser = async () => {
    try {
      const response = await api.get<User>('/auth/me')
      user.value = response.data
    } catch (error) {
      console.error('Ошибка получения данных пользователя:', error)
      logout()
    }
  }

  const setupTwoFactor = async () => {
    try {
      const response = await api.post('/auth/2fa/setup')
      return response.data
    } catch (error: any) {
      const message = error.response?.data?.detail || 'Ошибка настройки 2FA'
      toast.error(message)
      throw error
    }
  }

  const enableTwoFactor = async (totpCode: string) => {
    try {
      await api.post('/auth/2fa/enable', { totp_code: totpCode })
      await fetchUser()
      toast.success('2FA успешно включено')
    } catch (error: any) {
      const message = error.response?.data?.detail || 'Ошибка включения 2FA'
      toast.error(message)
      throw error
    }
  }

  const disableTwoFactor = async (password: string, totpCode: string) => {
    try {
      await api.post('/auth/2fa/disable', { 
        password, 
        totp_code: totpCode 
      })
      await fetchUser()
      toast.success('2FA успешно отключено')
    } catch (error: any) {
      const message = error.response?.data?.detail || 'Ошибка отключения 2FA'
      toast.error(message)
      throw error
    }
  }

  // Инициализация при загрузке
  const init = async () => {
    if (token.value) {
      await fetchUser()
    }
  }

  return {
    // State
    user,
    token,
    refreshToken,
    isLoading,
    
    // Getters
    isAuthenticated,
    isTwoFactorEnabled,
    
    // Actions
    login,
    register,
    logout,
    fetchUser,
    setupTwoFactor,
    enableTwoFactor,
    disableTwoFactor,
    init
  }
}) 