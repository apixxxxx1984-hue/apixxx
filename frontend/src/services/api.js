const API_BASE = process.env.API_BASE || 'http://localhost:8000'

export async function generateAd(payload) {
  const r = await fetch(`${API_BASE}/api/generate`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  })
  if (!r.ok) throw new Error('Network response was not ok')
  return await r.json()
}