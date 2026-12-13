import { useEffect, useState } from 'react'

type ReadinessPercent = number
type CharterPercent = number
type ContextPercent = number
type RequirementsPercent = number

interface SpecReadiness {
  charterPercent: CharterPercent
  contextPercent: ContextPercent
  requirementsPercent: RequirementsPercent
  overallPercent: ReadinessPercent
}

export const useSpecReadiness = (projectId?: string): SpecReadiness => {
  const [readiness, setReadiness] = useState<SpecReadiness>({
    charterPercent: 0,
    contextPercent: 0,
    requirementsPercent: 0,
    overallPercent: 0,
  })

  useEffect(() => {
    if (!projectId) return

    // TODO: Fetch from API
    // const fetchReadiness = async () => {
    //   const response = await fetch(`/api/v1/projects/${projectId}/readiness`)
    //   const data = await response.json()
    //   setReadiness(data)
    // }

    // fetchReadiness()

    // Mock data for now
    setReadiness({
      charterPercent: 60,
      contextPercent: 40,
      requirementsPercent: 25,
      overallPercent: Math.round((60 + 40 + 25) / 3),
    })
  }, [projectId])

  return readiness
}