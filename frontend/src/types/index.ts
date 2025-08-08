// Пользователь
export interface User {
  id: number
  username: string
  email: string
  full_name?: string
  two_factor_enabled: boolean
  created_at: string
  updated_at?: string
  last_login?: string
}

// Аутентификация
export interface LoginRequest {
  username: string
  password: string
  totp_code?: string
}

export interface Token {
  access_token: string
  token_type: string
  refresh_token?: string
  expires_in: number
}

export interface TwoFactorSetup {
  secret: string
  qr_code: string
  backup_codes: string[]
}

// Конверты
export interface Envelope {
  id: number
  user_id: number
  name: string
  description?: string
  budget_amount: number
  spent_amount: number
  notification_threshold: number
  notifications_enabled: boolean
  is_active: boolean
  color: string
  created_at: string
  updated_at?: string
}

export interface EnvelopeCreate {
  name: string
  description?: string
  budget_amount: number
  notification_threshold?: number
  color?: string
}

export interface EnvelopeUpdate {
  name?: string
  description?: string
  budget_amount?: number
  notification_threshold?: number
  notifications_enabled?: boolean
  color?: string
}

// Транзакции
export interface Transaction {
  id: number
  user_id: number
  envelope_id?: number
  amount: number
  description: string
  category?: string
  transaction_type: 'expense' | 'income'
  status: 'pending' | 'confirmed' | 'rejected'
  is_from_screenshot: boolean
  screenshot_path?: string
  ocr_text?: string
  confidence_score?: number
  transaction_date: string
  created_at: string
  updated_at?: string
}

export interface TransactionCreate {
  amount: number
  description: string
  category?: string
  transaction_type?: 'expense' | 'income'
  envelope_id?: number
  transaction_date?: string
}

export interface TransactionUpdate {
  amount?: number
  description?: string
  category?: string
  envelope_id?: number
  transaction_date?: string
}

// Статистика
export interface EnvelopeStats {
  envelope_id: number
  envelope_name: string
  budget_amount: number
  spent_amount: number
  remaining_amount: number
  spent_percentage: number
  is_over_budget: boolean
}

export interface TransactionStats {
  total_expenses: number
  total_income: number
  net_amount: number
  transaction_count: number
  average_transaction: number
} 