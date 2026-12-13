import { FC, ReactNode } from 'react'
import { useUIStore } from '@/app/store'
import { Outlet } from 'react-router-dom'
import { Badge } from '@/components/Badge'

export const WorkspaceLayout: FC = () => {
  const { sidebarCollapsed } = useUIStore()

  return (
    <div className="min-h-screen overflow-x-hidden">
      {/* Sidebar */}
      <aside className={`fixed left-0 top-0 bottom-0 w-64 bg-gray-800 text-white transition-transform duration-300 ${
        sidebarCollapsed ? 'transform translate-x-full' : 'transform translate-x-0'
      }`}>
        <div className="h-full flex flex-col p-4">
          <h2 className="text-xl font-bold mb-6">Wasl Studio</h2>

          <nav className="space-y-2">
            <button
              onClick={() => {}}
              className={`flex items-center px-3 py-2 rounded hover:bg-gray-700 transition-colors ${
                sidebarCollapsed ? 'hidden' : 'block'
              }`}
            >
              <span className="sr-only">Projects</span>
            </button>

            <button
              onClick={() => {}}
              className={`flex items-center px-3 py-2 rounded hover:bg-gray-700 transition-colors ${
                sidebarCollapsed ? 'hidden' : 'block'
              }`}
            >
              <span className="sr-only">Requirements</span>
            </button>

            <button
              onClick={() => {}}
              className={`flex items-center px-3 py-2 rounded hover:bg-gray-700 transition-colors ${
                sidebarCollapsed ? 'hidden' : 'block'
              }`}
            >
              <span className="sr-only">Assessment</span>
            </button>
          </nav>

          {/* Collapse toggle */}
          <button
            onClick={() => {}}
            className="mt-auto flex items-center justify-center h-10 w-full text-gray-400 hover:text-white"
            aria-label="Toggle sidebar">
            <svg
              className="w-5 h-5"
              viewBox="0 0 24 24"
              fill="currentColor"
            >
              <path
                d="M6 18l8-8 8 8-2.08-2.08L18 7l-8 8-8-8 2.08 2.08L7 15l8 8z"
              />
            </svg>
          </button>
        </div>
      </aside>

      {/* Main content */}
      <div className={`ml-64 transition-transform duration-300 ${
        sidebarCollapsed ? 'ml-20' : 'ml-64'
      } min-h-screen`}>
        <header className="h-14 bg-white border-b border-gray-200 flex items-center px-6 shadow">
          <div className="flex items-center gap-4">
            <span className="text-gray-800 font-medium">Wasl Studio</span>

            <div className="flex items-center gap-2">
              {/* User avatar or initials */}
              <Badge variant="default">AA</Badge>

              {/* Notifications */}
              <Badge variant="default" className="h-5 w-5">
                <svg
                  className="h-4 w-4"
                  viewBox="0 0 24 24"
                  fill="none"
                  stroke="currentColor"
                  strokeWidth={2}
                >
                  <circle cx="18" cy="5" r="3" />
                  <circle cx="6" cy="12" r="3" />
                  <circle cx="18" cy="19" r="3" />
                </svg>
              </Badge>
            </div>
          </div>
        </header>

        <main className="p-6 overflow-y-auto">
          <Outlet />
        </main>
      </div>
    </div>
  )
}