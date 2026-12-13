import { useState } from 'react'
import { useUIStore } from '@/app/store'
import { projectsApi } from '@/features/projects/api/projectsApi'

export const KpiTableEditor = ({
  initialKpis,
  onKpiChange,
  onAdd,
  onRemove,
}: {
  initialKpis?: KPIMetric[]
  onKpiChange: (id: string, field: keyof KPIMetric, value: string) => void
  onAdd: () => void
  onRemove: (id: string) => void
}) => {
  const [kpis, setKpis] = useState<KPIMetric[]>(initialKpis || [])
  const { setSidebarCollapsed } = useUIStore()

  const handleAdd = () => {
    onAdd()
    setSidebarCollapsed(true)
  }

  const handleRemove = (id: string) => {
    onRemove(id)
    setSidebarCollapsed(true)
  }

  const handleKpiChange = (
    id: string,
    field: keyof KPIMetric,
    value: string
  ) => {
    onKpiChange(id, field, value)
    setSidebarCollapsed(true)
  }

  return (
    <div className="space-y-3">
      <div className="flex items-center justify-between mb-2">
        <span className="text-sm font-medium">KPIs</span>
        <button
          onClick={handleAdd}
          className="bg-blue-600 text-white px-2 py-1 rounded text-xs hover:bg-blue-700"
        >
          Add KPI
        </button>
      </div>

      {kpis.map((kpi) => (
        <div
          key={kpi.id}
          className="flex space-x-3 rounded border p-2 shadow-sm"
        >
          <input
            value={kpi.metric || ''}
            onChange={(e) => handleKpiChange(kpi.id, 'metric', e.target.value)}
            placeholder="Metric"
            className="flex-1 shadow appearance-none border rounded w-full py-1 px-2 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          />
          <input
            value={kpi.baseline || ''}
            onChange={(e) => handleKpiChange(kpi.id, 'baseline', e.target.value)}
            placeholder="Baseline"
            className="w-24 shadow appearance-none border rounded w-full py-1 px-2 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          />
          <input
            value={kpi.target || ''}
            onChange={(e) => handleKpiChange(kpi.id, 'target', e.target.value)}
            placeholder="Target"
            className="w-24 shadow appearance-none border rounded w-full py-1 px-2 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          />
          <button
            onClick={() => handleRemove(kpi.id)}
            className="text-red-500 hover:text-red-800 text-xs"
          >
            ❌
          </button>
        </div>
      ))}

      <div className="flex items-center justify-end">
        <button
          onClick={handleAdd}
          className="bg-green-500 text-white px-3 py-1 rounded text-sm hover:bg-green-600"
        >
          Add KPI
        </button>
      </div>
    </div>
  )
}