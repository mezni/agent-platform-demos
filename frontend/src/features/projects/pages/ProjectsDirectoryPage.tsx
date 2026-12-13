import { useEffect } from 'react'
import { useUIStore } from '@/app/store'
import { projectsApi } from '@/features/projects/api/projectsApi'

export const ProjectsDirectoryPage = () => {
  const { setActiveProjectId } = useUIStore()
  const [projects, setProjects] = useState<any[]>([])

  useEffect(() => {
    projectsApi.list().then((data) => setProjects(data))
  }, [])

  const handleSelect = (project: any) => {
    setActiveProjectId(project.id)
  }

  return (
    <div className="min-h-screen p-4">
      <h1 className="text-2xl font-bold mb-4">Projects Directory</h1>
      <p className="text-gray-600 mb-6">
        Browse and manage your architecture projects.
      </p>

      <div className="bg-white rounded-lg p-4 mb-6 shadow">
        <h2 className="text-lg font-medium mb-3">Projects</h2>
        {projects.length === 0 ? (
          <p className="text-gray-500">No projects found.</p>
        ) : (
          <ul className="space-y-2 text-sm">
            {projects.map((project) => (
              <li
                key={project.id}
                onClick={() => handleSelect(project)}
                className="cursor-pointer hover:text-blue-600 transition-colors"
              >
                <strong>{project.name}</strong> {project.code}
                <span className="text-gray-500 ml-2">{project.archetype}</span>
              </li>
            ))}
          </ul>
        )}
      </div>

      <div>
        <button
          onClick={() => setActiveProjectId(null)}
          className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700 mb-4"
        >
          Create New Project
        </button>
      </div>
    </div>
  )
}