import { useEffect, useState } from 'react'
import { getHealth, type HealthResponse } from './api/health'
import './App.css'

function App() {
  const [health, setHealth] = useState<HealthResponse | null>(null)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    getHealth()
      .then(setHealth)
      .catch((caughtError: unknown) => {
        setError(caughtError instanceof Error ? caughtError.message : 'Unknown error')
      })
  }, [])

  return (
    <main>
      <h1>QueueWise</h1>
      {health && <p>Backend connected: {health.service} ({health.status})</p>}
      {error && <p>Backend unavailable: {error}</p>}
    </main>
  )
}

export default App
