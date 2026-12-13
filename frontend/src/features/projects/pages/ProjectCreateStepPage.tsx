import { useState } from 'react'
import { useUIStore } from '@/app/store'
import { ProjectCharterForm } from '@/features/projects/components/ProjectCharterForm'

export const ProjectCreateStepPage = () => {
  const [step, setStep] = useState(1)
  const [formValues, setFormValues] = useState({
    name: '',
    code: '',
    archetype: '',
    owner: '',
    targetWindow: '',
    summary: '',
  })

  const steps = [
    'Charter',
    'Business Context',
    'KPIs',
    'Ready',
  ]

  const handleNext = () => {
    setStep((prev) => prev + 1)
  }

  const handlePrev = () => {
    setStep((prev) => Math.max(prev - 1, 1))
  }

  const onCharterSubmit = (values: {
    name: string
    code: string
    archetype: string
    owner: string
    targetWindow: string
    summary: string
  }) => {
    setFormValues(values)
    handleNext()
  }

  const onContextSubmit = (values: {
    problemStatement: string
    stakeholders: string
    inScope: string
    outOfScope: string
    risks: string
  }) => {
    // TODO: submit business context
    handleNext()
  }

  const onKpiSubmit = (kpis: any[]) => {
    // TODO: submit KPIs
    handleNext()
  }

  if (step >= steps.length) {
    return <div>Project creation complete!</div>
  }

  return (
    <div className="min-h-screen p-4">
      <h1 className="text-2xl font-bold mb-6">
        Create New Project — {steps[step - 1]}
      </h1>

      <nav className="mb-4 flex space-x-2">
        {steps.map((s, i) => (
          <div
            key={i}
            className={
              i < step - 1
                ? 'bg-blue-500 text-white'
                : i === step - 1
                  ? 'bg-blue-100 text-blue-600'
                  : 'bg-gray-200 text-gray-500'
            }
          >
            {s}
          </div>
        ))}
      </nav>

      <div className="bg-white rounded-lg p-6 shadow mb-6">
        {step === 1 && (
          <ProjectCharterForm
            initialValues={formValues}
            onSubmit={onCharterSubmit}
          />
        )}
        {step === 2 && (
          <div>
            <h2 className="text-semibold mb-4">Business Context</h2>
            {/* BusinessContextEditor would go here */}
            <p>Business context editor placeholder</p>
            <button onClick={handlePrev} className="mr-2 mr-2">
              ← Prev
            </button>
            <button onClick={handleNext} className="bg-blue-600 text-white px-4 py-2 rounded">
              Next →
            </button>
          </div>
        )}
        {step === 3 && (
          <div>
            <h2 className="text-semibold mb-4">KPIs</h2>
            {/* KpiTableEditor would go here */}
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