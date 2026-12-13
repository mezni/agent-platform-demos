import { useEffect } from 'react'
import { useUIStore } from '@/app/store'
import { projectsApi } from '@/features/projects/api/projectsApi'

export const HomeDashboardPage = () => {
  const { setActiveProjectId } = useUIStore()

  useEffect(() => {
    // Could fetch dashboard data here
  }, [])

  return (
    <div className="min-h-screen p-4">
      <h1 className="text-2xl font-bold mb-4">Welcome to Wasl Studio</h1>
      <p className="text-gray-600 mb-6">
        Manage your architecture projects from charter to deployment.
      </p>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
        <div>
          <button
            onClick={() => setActiveProjectId(null)}
            className="bg-white border border-gray-300 rounded px-4 py-3 hover:bg-gray-50 transition-colors"
          >
            Create New Project
          </button>
        </div>
        <div>
          <button
            className="bg-white border border-gray-300 rounded px-4 py-3 hover:bg-gray-50 transition-colors"
          >
            View Projects Directory
          </button>
        </div>
        <div>
          <button
            className="bg-white border border-gray-300 rounded px-4 py-3 hover:bg-gray-50 transition-colors"
          >
            Team Collaboration
          </button>
        </div>
      </div>
    </div>
  )
}