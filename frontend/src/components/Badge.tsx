import { FC, ReactNode } from 'react'

export type BadgeVariant = 'default' | 'primary' | 'secondary' | 'success' | 'warning' | 'danger'

export interface BadgeProps {
  variant?: BadgeVariant
  className?: string
  children: ReactNode
}

export const Badge: FC<BadgeProps> = ({
  variant = 'default',
  className,
  children,
}) => {
  const variants = {
    default: 'bg-gray-100 text-gray-800',
    primary: 'bg-blue-100 text-blue-800',
    secondary: 'bg-gray-100 text-gray-700',
    success: 'bg-green-100 text-green-800',
    warning: 'bg-yellow-100 text-yellow-800',
    danger: 'bg-red-100 text-red-800',
  }

  return (
    <span className={`inline-flex items-center rounded border px-2.5 py-0.5 text-xs font-medium ${variants[variant]} ${className || ''}`}>
      {children}
    </span>
  )
}