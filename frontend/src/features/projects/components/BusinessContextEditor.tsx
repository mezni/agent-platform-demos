import { useState } from 'react'
import { useUIStore } from '@/app/store'
import { projectsApi } from '@/features/projects/api/projectsApi'

export const BusinessContextEditor = ({
  initialValues,
  onSubmit,
}: {
  initialValues?: {
    problemStatement: string
    stakeholders: string
    inScope: string
    outOfScope: string
    risks: string
  }
  onSubmit: (values: {
    problemStatement: string
    stakeholders: string
    inScope: string
    outOfScope: string
    risks: string
  }) => void
}) => {
  const [form, setForm] = useState<{
    problemStatement: string
    stakeholders: string
    inScope: string
    outOfScope: string
    risks: string
  }>(initialValues || {})
  const { setSidebarCollapsed } = useUIStore()

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    onSubmit(form)
    setSidebarCollapsed(true)
  }

  const handleChange = (
    e: React.ChangeEvent<HTMLTextAreaElement | HTMLInputElement>
  ) => {
    const { name, value } = e.target
    setForm({ ...form, [name]: value })
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <div>
        <label className="block text-sm font-medium mb-1">Problem Statement</label>
        <textarea
          name="problemStatement"
          value={form.problemStatement || ''}
          onChange={handleChange}
          rows={3}
          className="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none"
        ></textarea>
      </div>

      <div>
        <label className="block text-sm font-medium mb-1">Stakeholders</label>
        <textarea
          name="stakeholders"
          value={form.stakeholders || ''}
          onChange={handleChange}
          rows={3}
          className="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none"
        ></textarea>
      </div>

      <div>
        <label className="block text-sm font-medium mb-1">In Scope</label>
        <textarea
          name="inScope"
          value={form.inScope || ''}
          onChange={handleChange}
          rows={3}
          className="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none"
        ></textarea>
      </div>

      <div>
        <label className="block text-sm font-medium mb-1">Out of Scope</label>
        <textarea
          name="outOfScope"
          value={form.outOfScope || ''}
          onChange={handleChange}
          rows={3}
          className="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none"
        ></textarea>
      </div>

      <div>
        <label className="block text-sm font-medium mb-1">Risks</label>
        <textarea
          name="risks"
          value={form.risks || ''}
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
          Save Context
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