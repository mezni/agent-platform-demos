import { FC, ReactNode } from 'react'

export interface ProgressBarProps {
  value: number // 0-100
  max?: number
  className?: string
  children?: ReactNode
}

export const ProgressBar: FC<ProgressBarProps> = ({
  value,
  max = 100,
  className,
  children,
}) => {
  const percentage = (value / max) * 100

  return (
    <div className={`w-full rounded-full bg-gray-200 overflow-hidden ${className || ''}`}>
      <div
        className={`h-2 rounded-full bg-blue-600 transition-colors duration-300 ease-out min-w-0`}
        style={{ width: `${percentage}%` }}
      >
        {children || `${Math.round(percentage)}%`}
      </div>
    </div>
  )
}