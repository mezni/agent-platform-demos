import { useState } from 'react'
import { useUIStore } from '@/app/store'
import { projectsApi } from '@/features/projects/api/projectsApi'
import { KPIMetric } from '@/features/projects/api/projectsApi'

export const ProjectCharterForm = ({
  initialValues,
  onSubmit,
}: {
  initialValues?: ProjectFormValues
  onSubmit: (values: ProjectFormValues) => void
}) => {
  const [form, setForm] = useState<ProjectFormValues>(initialValues || {})
  const { setSidebarCollapsed } = useUIStore()

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    onSubmit(form)
    setSidebarCollapsed(true)
  }

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    const { value, name } = e.target
    setForm({ ...form, [name]: value })
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <div>
        <label className="block text-sm font-medium mb-1">Name</label>
        <input
          type="text"
          name="name"
          value={form.name || ''}
          onChange={handleChange}
          required
          className="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
        />
      </div>

      <div>
        <label className="block text-sm font-medium mb-1">Code</label>
        <input
          type="text"
          name="code"
          value={form.code || ''}
          onChange={handleChange}
          placeholder="e.g. clinverify"
          className="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
        />
      </div>

      <div>
        <label className="block text-sm font-medium mb-1">Archetype</label>
        <select
          name="archetype"
          value={form.archetype || ''}
          onChange={handleChange}
          className="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
        >
          <option value="">Select archetype</option>
          <option value="greenfield">Greenfield</option>
          <option value="modernization">Modernization</option>
          <option value="integration">Integration</option>
          <option value="data-platform">Data Platform</option>
          <option value="ai-enablement">AI Enablement</option>
        </select>
      </div>

      <div>
        <label className="block text-sm font-medium mb-1">Owner</label>
        <input
          type="text"
          name="owner"
          value={form.owner || ''}
          onChange={handleChange}
          required
          className="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
        />
      </div>

      <div>
        <label className="block text-sm font-medium mb-1">Target Window</label>
        <input
          type="text"
          name="targetWindow"
          value={form.targetWindow || ''}
          onChange={handleChange}
          required
          className="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
        />
      </div>

      <div>
        <label className="block text-sm font-medium mb-1">Summary</label>
        <textarea
          name="summary"
          value={form.summary || ''}
          onChange={handleChange}
          rows={3}
          className="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none"
        ></textarea>
      </div>

      <div className="flex items-center justify-end space-x-2">
        <button
          type="submit"
          className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
        >
          Create Project
        </button>
        <button
          type="button"
          onClick={() => setSidebarCollapsed(true)}
          className="bg-gray-200 text-gray-700 px-4 py-2 rounded hover:bg-gray-300"
        >
          Cancel
        </button>
      </div>
    </form>
  )
}

type ProjectFormValues = {
  name: string
  code: string
  archetype: string
  owner: string
  targetWindow: string
  summary: string
}