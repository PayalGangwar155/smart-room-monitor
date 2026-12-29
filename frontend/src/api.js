const API_URL = 'http://127.0.0.1:8000'

export async function getLatestReading() {
  const response = await fetch(`${API_URL}/readings/latest`)
  if (!response.ok) {
    throw new Error('Could not load reading')
  }
  return response.json()
}