import { useState } from 'react'
import { useUIStore } from '@/app/store'
import { requirementsApi } from '@/features/requirements/api/requirementsApi'

export const RequirementSlideOverDrawer = ({
  projectId,
  initialRequirements,
}: {
  projectId: string
  initialRequirements?: any[]
}) => {
  const [open, setOpen] = useState(false)
  const [form, setForm] = useState({
    title: '',
    category: 'Functional',
    priority: 'Must',
    story: '',
    acceptanceCriteria: [],
  })
  const { setSidebarCollapsed } = useUIStore()

  const handleOpen = () => setOpen(true)
  const handleClose = () => {
    setForm({
      title: '',
      category: 'Functional',
      priority: 'Must',
      story: '',
      acceptanceCriteria: [],
    })
    setOpen(false)
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    try {
      await requirementsApi.capture(projectId, form as any)
      handleClose()
      setSidebarCollapsed(true)
    } catch (error) {
      console.error('Failed to capture requirement', error)
    }
  }

  return (
    <div>
      <button
        onClick={handleOpen}
        className="fixed top-4 right-4 bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700 shadow-lg"
        aria-label="Add new requirement"
      >
        + Add Requirement
      </button>

      {open && (
        <div className="fixed inset-0 bg-black/50 backdrop-blur-sm z-50 flex items-center justify-center p-6">
          <div className="bg-white rounded-lg p-8 w-full max-w-lg shadow-xl transform scale-95 opacity-100 transition-all duration-300">
            <h2 className="text-xl font-bold mb-4">Capture New Requirement</h2>

            <form onSubmit={handleSubmit} className="space-y-4">
              <div>
                <label className="block text-sm font-medium mb-1">Title</label>
                <input
                  type="text"
                  name="title"
                  value={form.title}
                  onChange={(e) =>
                    setForm({ ...form, title: e.target.value })
                  }
                  required
                  minLength={3}
                  maxLength={240}
                  className="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  placeholder="Enter requirement title"
                />
              </div>

              <div>
                <label className="block text-sm font-medium mb-1">Category</label>
                <select
                  name="category"
                  value={form.category}
                  onChange={(e) =>
                    setForm({ ...form, category: e.target.value })
                  }
                  className="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                >
                  <option value="Functional">Functional</option>
                  <option value="Non-Functional">Non-Functional</option>
                  <option value="Security">Security</option>
                  <option value="Data & AI">Data & AI</option>
                  <option value="Integration">Integration</option>
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium mb-1">Priority</label>
                <select
                  name="priority"
                  value={form.priority}
                  onChange={(e) =>
                    setForm({ ...form, priority: e.target.value })
                  }
                  className="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                >
                  <option value="Must">Must</option>
                  <option value="Should">Should</option>
                  <option value="Could">Could</option>
                  <option value="Wont">Wont</option>
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium mb-1">User Story</label>
                <textarea
                  name="story"
                  value={form.story}
                  onChange={(e) =>
                    setForm({ ...form, story: e.target.value })
                  }
                  rows={3}
                  className="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none"
                  placeholder="Describe the user story..."
                ></textarea>
              </div>

              <div>
                <label className="block text-sm font-medium mb-1">Acceptance Criteria</label>
                <textarea
                  name="acceptanceCriteria"
                  value={form.acceptanceCriteria.join('\n')}
                  onChange={(e) =>
                    setForm({
                      ...form,
                      acceptanceCriteria: e.target.value
                        .split('\n')
                        .filter((s: string) => s.trim())
                        .map((s: string) => s.trim()),
                    })
                  }
                  rows={3}
                  className="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none"
                  placeholder="One criterion per line..."
                ></textarea>
                <p className="text-xs text-gray-500 mt-1">
                  One criterion per line
                </p>
              </div>

              <div className="flex items-center justify-end space-x-2">
                <button
                  type="button"
                  onClick={handleClose}
                  className="bg-gray-200 text-gray-700 px-3 py-1 rounded hover:bg-gray-300"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
                >
                  Capture
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  )
}