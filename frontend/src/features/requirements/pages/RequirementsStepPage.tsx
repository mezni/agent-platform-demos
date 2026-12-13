import { useEffect } from 'react'
import { useUIStore } from '@/app/store'
import { requirementsApi } from '@/features/requirements/api/requirementsApi'
import { RequirementsLedgerTable } from '@/features/requirements/components/RequirementsLedgerTable'
import { RequirementSlideOverDrawer } from '@/features/requirements/components/RequirementSlideOverDrawer'
import { StatusCycleBadge } from '@/features/requirements/components/StatusCycleBadge'

export const RequirementsStepPage = ({
  projectId,
}: {
  projectId: string
}) => {
  const { setActiveProjectId } = useUIStore()
  const [stats, setStats] = useState({
    total: 0,
    approved: 0,
    approvalPercent: 0,
    byStatus: {},
  })

  useEffect(() => {
    requirementsApi.getStats(projectId).then(setStats)
  }, [projectId])

  const handleAddRequirement = () => {
    // Open slide-over drawer
  }

  return (
    <div className="min-h-screen p-4">
      <div className="flex items-center justify-between mb-4">
        <h1 className="text-2xl font-bold">
          Requirements Ledger — {projectId}
        </h1>
        <button
          onClick={handleAddRequirement}
          className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
          aria-label="Add new requirement"
        >
          + Add Requirement
        </button>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        {/* Stats cards */}
        <div className="lg:col-span-2 bg-white rounded-lg p-4 shadow">
          <div className="flex justify-between items-start mb-3">
            <div>
              <p className="text-sm text-gray-500">Total Requirements</p>
              <p className="text-3xl font-bold">{stats.total}</p>
            </div>
            <StatusCycleBadge status="Draft" />
          </div>
          <div>
            <p className="text-sm text-gray-500">Approved</p>
            <p className="text-3xl font-bold text-green-600">{stats.approved}</p>
          </div>
          <div>
            <p className="text-sm text-gray-500">Approval Rate</p>
            <p className="text-xl font-bold">{stats.approvalPercent}%</p>
          </div>
        </div>

        {/* Ledger table */}
        <RequirementsLedgerTable projectId={projectId} />
      </div>

      {/* Slide-over drawer for adding requirements */}
      <RequirementSlideOverDrawer projectId={projectId} />

      <div className="mt-6">
        <p className="text-sm text-gray-500">
          Tip: Use the cycle status to progress requirements through Draft → Reviewed → Approved
        </p>
      </div>
    </div>
  )
}