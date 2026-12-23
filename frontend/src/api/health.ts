export type HealthResponse = {
  status: string
  service: string
}

export async function getHealth(): Promise<HealthResponse> {
  const configuredApiBaseUrl = import.meta.env.VITE_API_BASE_URL as string | undefined
  const apiBaseUrl =
    configuredApiBaseUrl ||
    `${window.location.protocol}//${window.location.hostname}:8000/api/v1`

  const response = await fetch(`${apiBaseUrl}/health`)

  if (!response.ok) {
    throw new Error(`Backend health check failed: ${response.status}`)
  }

  return response.json()
}
