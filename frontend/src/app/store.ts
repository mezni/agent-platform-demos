import create from 'zustand'

export type UIState = {
  sidebarCollapsed: boolean
  activeProjectId: UUID | null
  setSidebarCollapsed: (collapsed: boolean) => void
  setActiveProjectId: (id: UUID | null) => void
}

export const useUIStore = create<UIState>((set) => ({
  sidebarCollapsed: false,
  activeProjectId: null,
  setSidebarCollapsed: (collapsed) => set({ sidebarCollapsed: collapsed }),
  setActiveProjectId: (id) => set({ activeProjectId: id }),
}))