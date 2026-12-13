import { axios } from '@/services/apiClient'

export interface ProjectFormValues {
  name: string
  code: string
  archetype: string
  owner: string
  targetWindow: string
  summary: string
}

export interface KPIMetric {
  id: string
  metric: string
  baseline: string
  target: string
}

export interface BusinessContextFormValues {
  problemStatement: string
  stakeholders: string
  inScope: string
  outOfScope: string
  risks: string
  kpis: KPIMetric[]
}

export interface ProjectSummary {
  id: string
  name: string
  code: string
  archetype: string
  owner: string
  targetWindow: string
  summary: string
  contextCompleteness: number
  charterCompleteness: number
}

export const projectsApi = {
  list: async (search?: string) => {
    const { data } = await axios.get('/api/v1/projects', {
      params: search ? { search } : undefined,
    })
    return data
  },

  create: async (form: ProjectFormValues) => {
    const { data } = await axios.post('/api/v1/projects', form)
    return data
  },

  get: async (projectId: string) => {
    const { data } = await axios.get(`/api/v1/projects/${projectId}`)
    return data
  },

  updateCharter: async (projectId: string, form: ProjectFormValues) => {
    const { data } = await axios.patch(`/api/v1/projects/${projectId}`, form)
    return data
  },

  updateContext: async (projectId: string, form: BusinessContextFormValues) => {
    const { data } = await axios.put(`/api/v1/projects/${projectId}/context`, form)
    return data
  },
}