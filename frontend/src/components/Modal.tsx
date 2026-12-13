import { FC, ReactNode, useState } from 'react'

export interface ModalProps {
  isOpen: boolean
  onRequestClose?: () => void
  title: string
  children: ReactNode
  confirmText?: string
  cancelText?: string
  onConfirm?: () => void
}

export const Modal: FC<ModalProps> = ({
  isOpen,
  onRequestClose,
  title,
  children,
  confirmText = 'Confirm',
  cancelText = 'Cancel',
  onConfirm,
}) => {
  const handleClose = () => {
    setOpen(false)
    onRequestClose?.()
  }

  if (!isOpen) {
    return null
  }

  return (
    <div className="fixed inset-0 z-40 flex items-center justify-center">
      <div className="bg-white rounded-lg p-6 w-full max-w-md shadow-xl transform overflow-hidden max-h-[90vh]">
        <div className="flex items-center justify-between border-b pb-3">
          <h2 className="text-xl font-bold">{title}</h2>
          <button
            onClick={handleClose}
            className="text-gray-400 hover:text-gray-600"
            aria-label="Close modal"
          >
            ×
          </button>
        </div>

        <div className="pb-4">{children}</div>

        <div className="flex items-center justify-end space-x-2 pt-4">
          <button
            onClick={handleClose}
            className="flex-1 bg-gray-200 text-gray-700 px-4 py-2 rounded hover:bg-gray-300"
          >
            {cancelText}
          </button>
          <button
            onClick={onConfirm || handleClose}
            className="flex-1 bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
          >
            {confirmText}
          </button>
        </div>
      </div>
    </div>
  )
}