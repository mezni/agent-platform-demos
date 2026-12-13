import { axios } from '@/services/apiClient'

export interface RequirementFormValues {
  title: string
  category: string
  priority: string
  story: string
  acceptanceCriteria: string[]
}

export interface RequirementItem {
  id: string
  code: string
  title: string
  category: string
  priority: string
  status: string
  story: string
  acceptanceCriteria: string[]
  position: number
  isApproved: boolean
}

export interface RequirementFilter {
  status?: string
  category?: string
  priority?: string
  search?: string
}

export interface RequirementStats {
  total: number
  approved: number
  approvalPercent: number
  byStatus: Record<string, number>
}

export const requirementsApi = {
  list: async (
    projectId: string,
    filters?: RequirementFilter
  ) => {
    const params = new URLSearchParams()
    if (filters?.status) params.append('status', filters.status)
    if (filters?.category) params.append('category', filters.category)
    if (filters?.priority) params.append('priority', filters.priority)
    if (filters?.search) params.append('search', filters.search)

    const { data } = await axios.get(
      `/api/v1/projects/${projectId}/requirements?${params.toString()}`,
      {}
    )
    return data
  },

  capture: async (projectId: string, form: RequirementFormValues) => {
    const { data } = await axios.post(
      `/api/v1/projects/${projectId}/requirements`,
      form
    )
    return data
  },

  update: async (
    projectId: string,
    requirementId: string,
    form: Partial<RequirementFormValues>
  ) => {
    const { data } = await axios.patch(
      `/api/v1/projects/${projectId}/requirements/${requirementId}`,
      form
    )
    return data
  },

  cycleStatus: async (projectId: string, requirementId: string) => {
    const { data } = await axios.post(
      `/api/v1/projects/${projectId}/requirements/${requirementId}/cycle-status`
    )
    return data
  },

  getStats: async (projectId: string) => {
    const { data } = await axios.get(
      `/api/v1/projects/${projectId}/requirements/stats`
    )
    return data
  },
}