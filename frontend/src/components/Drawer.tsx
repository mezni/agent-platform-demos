import { FC, ReactNode, useState } from 'react'

export type DrawerSide = 'left' | 'right'

export type DrawerSize = 'sm' | 'md' | 'lg' | 'xl'

export interface DrawerProps {
  isOpen: boolean
  onClose: () => void
  side?: DrawerSide
  size?: DrawerSize
  title?: string
  children: ReactNode
}

export const Drawer: FC<DrawerProps> = ({
  isOpen,
  onClose,
  side = 'left',
  size = 'md',
  title,
  children,
}) => {
  const drawerWidth = {
    sm: '250px',
    md: '300px',
    lg: '400px',
    xl: '500px',
  }[size]

  const transformValue = side === 'left' ? 'translateX' : 'translateX'

  if (!isOpen) {
    return null
  }

  return (
    <div className="fixed inset-0 z-40">
      <div
        className={`fixed ${transformValue}-${side === 'left' ? 'left' : 'right'} top-0 bottom-0 w-${drawerWidth === '250px' ? '64' : drawerWidth === '300px' ? '72' : drawerWidth === '400px' ? '88' : '100'} bg-white transform transition-transform duration-300 ease-out ${transformValue}-${side === 'left' ? '0' : '-' + drawerWidth}`}
        onClick={onClose}
      >
        <div className="flex h-full items-start justify-between p-4 border-b">
          {title && (
            <h2 className="text-xl font-bold">{title}</h2>
          )}
          <button
            onClick={onClose}
            className="text-gray-400 hover:text-gray-600"
            aria-label="Close drawer"
          >
            ×
          </button>
        </div>

        <div className="flex h-full flex-col overflow-auto">{children}</div>
      </div>
    </div>
  )
}