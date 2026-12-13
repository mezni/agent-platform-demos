import { v4 as uuidv4 } from 'uuid'

export type UUID = string

export interface KPIMetric {
  id: UUID
  metric: string
  baseline: string
  target: string
}

export interface BusinessContext {
  problemStatement: string
  stakeholders: string
  inScope: string
  outOfScope: string
  risks: string
  kpis: KPIMetric[]
}

export interface ProjectFormValues {
  name: string
  code: string
  archetype: string
  owner: string
  targetWindow: string
  summary: string
}

export interface RequirementFormValues {
  title: string
  category: string
  priority: string
  story: string
  acceptanceCriteria: string[]
}

export interface RequirementItem {
  id: UUID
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

export interface ProjectSummary {
  id: UUID
  name: string
  code: string
  archetype: string
  owner: string
  targetWindow: string
  summary: string
  contextCompleteness: number
  charterCompleteness: number
}

export interface SpecReadiness {
  charterPercent: number
  contextPercent: number
  requirementsPercent: number
  overallPercent: number
}

export const enum Archetype {
  Greenfield = 'greenfield',
  Modernization = 'modernization',
  Integration = 'integration',
  DataPlatform = 'data-platform',
  AIEnablement = 'ai-enablement',
}

export const enum RequirementStatus {
  Draft = 'Draft',
  Reviewed = 'Reviewed',
  Approved = 'Approved',
}

export const enum MoSCoWPriority {
  Must = 'Must',
  Should = 'Should',
  Could = 'Could',
  Wont = 'Wont',
}