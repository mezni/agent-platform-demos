import { useState } from 'react'
import { useUIStore } from '@/app/store'
import { BusinessContextEditor } from '@/features/projects/components/BusinessContextEditor'

export const BusinessContextStepPage = () => {
  const [step, setStep] = useState(1)
  const [contextValues, setContextValues] = useState({
    problemStatement: '',
    stakeholders: '',
    inScope: '',
    outOfScope: '',
    risks: '',
  })

  const steps = ['Charter', 'Business Context', 'KPIs', 'Ready']

  const handleNext = () => setStep((prev) => Math.min(prev + 1, steps.length))
  const handlePrev = () => setStep((prev) => Math.max(prev - 1, 1))

  const onCharterSubmit = () => handlePrev()
  const onContextSubmit = (values: {
    problemStatement: string
    stakeholders: string
    inScope: string
    outOfScope: string
    risks: string
  }) => {
    setContextValues(values)
    handleNext()
  }

  const onKpiSubmit = () => handleNext()

  if (step > steps.length) {
    return <div>Project creation complete!</div>
  }

  return (
    <div className="min-h-screen p-4">
      <h1 className="text-2xl font-bold mb-6">
        Project Setup — {steps[step - 1]}
      </h1>

      <nav className="mb-4 flex space-x-2">
        {steps.map((s, i) => (
          <div
            key={i}
            className={
              i < step - 1 ? 'bg-blue-500 text-white' : i === step - 1 ? 'bg-blue-100 text-blue-600' : 'bg-gray-200 text-gray-500'
            }
          >
            {s}
          </div>
        ))}
      </nav>

      <div className="bg-white rounded-lg p-6 shadow mb-6">
        {step === 1 && (
          <div>
            <p>Charter step placeholder</p>
            <button onClick={handleNext} className="bg-blue-600 text-white px-4 py-2 rounded">
              Next →
            </button>
          </div>
        )}
        {step === 2 && (
          <BusinessContextEditor
            initialValues={contextValues}
            onSubmit={onContextSubmit}
          />
        )}
        {step === 3 && (
          <div>
            <h2 className="text-semibold mb-4">KPIs</h2>
            <p>KPI table editor placeholder</p>
            <button onClick={handlePrev} className="mr-2">
              ← Prev
            </button>
            <button onClick={handleNext} className="bg-blue-600 text-white px-4 py-2 rounded">
              Next →
            </button>
          </div>
        )}
        {step === 4 && (
          <div>
            <h2 className="text-semibold mb-4">Ready</h2>
            <p>Project readiness summary</p>
            <button onClick={handlePrev} className="mr-2">
              ← Prev
            </button>
          </div>
        )}
      </div>
    </div>
  )
}