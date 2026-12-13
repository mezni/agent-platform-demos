import { useState, useEffect } from 'react'
import { useUIStore } from '@/app/store'
import { requirementsApi } from '@/features/requirements/api/requirementsApi'
import { RequirementItem } from '@/features/requirements/api/requirementsApi'

export const RequirementsLedgerTable = ({
  projectId,
}: {
  projectId: string
}) => {
  const [requirements, setRequirements] = useState<RequirementItem[]>([])
  const [filters, setFilters] = useState<{
    status?: string
    category?: string
    priority?: string
    search?: string
  }>({})
  const { setSidebarCollapsed } = useUIStore()

  useEffect(() => {
    requirementsApi.list(projectId, filters).then((data) =>
      setRequirements(data)
    )
  }, [projectId, filters])

  const handleFilterChange = (e: React.ChangeEvent) => {
    const { name, value } = e.target
    setFilters({ ...filters, [name]: value })
  }

  const handleDelete = async (id: string) => {
    // TODO: call delete API
    setRequirements((prev) => prev.filter((r) => r.id !== id))
    setSidebarCollapsed(true)
  }

  const handleStatusCycle = async (id: string) => {
    // TODO: call cycle status API
    setSidebarCollapsed(true)
  }

  return (
    <div className="overflow-x-auto">
      <div className="bg-white rounded-lg p-4 shadow mb-4">
        <div className="flex items-center justify-between mb-3">
          <h2 className="text-lg font-medium">Requirements Ledger</h2>
          <button
            onClick={() => setSidebarCollapsed(false)}
            className="text-blue-600 hover underline text-sm"
          >
            Add Requirement
          </button>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-6 gap-2">
          <div>
            <label className="block text-xs font-medium mb-1">Status</label>
            <select
              onChange={handleFilterChange}
              name="status"
              className="shadow appearance-none border rounded w-full py-1 px-2 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            >
              <option value="">All statuses</option>
              <option value="Draft">Draft</option>
              <option value="Reviewed">Reviewed</option>
              <option value="Approved">Approved</option>
            </select>
          </div>
          <div>
            <label className="block text-xs font-medium mb-1">Category</label>
            <select
              onChange={handleFilterChange}
              name="category"
              className="shadow appearance-none border rounded w-full py-1 px-2 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            >
              <option value="">All categories</option>
              <option value="Functional">Functional</option>
              <option value="Non-Functional">Non-Functional</option>
              <option value="Security">Security</option>
              <option value="Data & AI">Data & AI</option>
              <option value="Integration">Integration</option>
            </select>
          </div>
          <div>
            <label className="block text-xs font-medium mb-1">Priority</label>
            <select
              onChange={handleFilterChange}
              name="priority"
              className="shadow appearance-none border rounded w-full py-1 px-2 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            >
              <option value="">All priorities</option>
              <option value="Must">Must</option>
              <option value="Should">Should</option>
              <option value="Could">Could</option>
              <option value="Wont">Wont</option>
            </select>
          </div>
          <div>
            <label className="block text-xs font-medium mb-1">Search</label>
            <input
              type="text"
              onChange={handleFilterChange}
              name="search"
              placeholder="Search title, code, story..."
              value={filters.search || ''}
              className="shadow appearance-none border rounded w-full py-1 px-2 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            />
          </div>
        </div>
      </div>

      <div className="bg-white rounded-lg p-4 shadow">
        <table className="w-full">
          <thead>
            <tr className="border-b">
              <th className="text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Code</th>
              <th className="text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Requirement</th>
              <th className="text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Category</th>
              <th className="text-left text-xs font-medium text-gray-500 uppercase tracking-wider">MoSCoW</th>
              <th className="text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Status</th>
              <th className="text-right text-xs font-medium text-gray-500 uppercase tracking-wider"></th>
            </tr>
          </thead>
          <tbody>
            {requirements.map((req) => (
              <tr key={req.id} className="hover:bg-gray-50">
                <td className="text-sm font-medium">{req.code}</td>
                <td className="text-sm line-clamp-2">{req.title}</td>
                <td className="text-sm">{req.category}</td>
                <td className="text-sm">
                  <span
                    className={
                      req.priority === 'Must'
                        ? 'bg-blue-100 text-blue-800 text-xs px-1 rounded'
                        : req.priority === 'Should'
                          ? 'bg-purple-100 text-purple-800 text-xs px-1 rounded'
                          : req.priority === 'Could'
                            ? 'bg-orange-100 text-orange-800 text-xs px-1 rounded'
                            : 'bg-green-100 text-green-800 text-xs px-1 rounded'
                    }
                  >
                    {req.priority}
                  </span>
                </td>
                <td className="text-sm">
                  <span
                    className={
                      req.status === 'Approved'
                        ? 'bg-green-100 text-green-800 text-xs px-2 rounded'
                        : req.status === 'Reviewed'
                          ? 'bg-yellow-100 text-yellow-800 text-xs px-2 rounded'
                          : 'bg-red-100 text-red-800 text-xs px-2 rounded'
                    }
                  >
                    {req.status}
                  </span>
                </td>
                <td className="text-right text-sm">
                  <button
                    onClick={() => handleDelete(req.id)}
                    className="text-red-500 hover:text-red-700 text-xs underline"
                  >
                    Delete
                  </button>
                  <button
                    onClick={() => handleStatusCycle(req.id)}
                    className="text-blue-500 hover-text-blue-700 text-xs underline ml-1"
                  >
                    Cycle
                  </button>
                </td>
              </tr>
            ))}
            {requirements.length === 0 && (
              <tr>
                <td colSpan={6} className="text-center text-gray-500 py-4">
                  No requirements found.
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </div>
  )
}