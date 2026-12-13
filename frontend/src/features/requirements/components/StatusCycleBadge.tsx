import { useState } from 'react'

type Status = 'Draft' | 'Reviewed' | 'Approved'

export const StatusCycleBadge = ({
  status,
}: {
  status: Status
}) => {
  const statusLabels: Record<Status, { label: string; className: string }> = {
    Draft: { label: 'Draft', className: 'bg-gray-100 text-gray-800' },
    Reviewed: { label: 'Reviewed', className: 'bg-yellow-100 text-yellow-800' },
    Approved: { label: 'Approved', className: 'bg-green-100 text-green-800' },
  }

  const { label, className } = statusLabels[status]

  return (
    <span className={`inline-flex items-center rounded border px-2.5 py-0.5 text-xs font-medium ${className}`}>
      {label}
    </span>
  )
}