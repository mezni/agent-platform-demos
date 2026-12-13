import { axios } from '@/services/apiClient'

export interface LoginCredentials {
  email: string
  password: string
}

export interface RegisterCredentials {
  email: string
  name: string
  password: string
}

export interface ArchitectProfile {
  id: string
  email: string
  name: string
  role: string
  avatarColor: string
  initials: string
}

export const login = async (credentials: LoginCredentials) => {
  const response = await axios.post('/api/v1/auth/login', credentials)
  return response.data
}

export const register = async (credentials: RegisterCredentials) => {
  const response = await axios.post('/api/v1/auth/register', credentials)
  return response.data
}

export const fetchCurrentArchitect = async (): Promise<ArchitectProfile> => {
  const response = await axios.get('/api/v1/auth/me')
  return response.data
}