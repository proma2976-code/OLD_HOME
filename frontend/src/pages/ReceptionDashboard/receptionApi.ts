const API_BASE = 'http://localhost:8000/api/reception'

export const FIXED_VISIT_SLOTS = [
  '10:00 AM - 12:00 PM',
  '04:00 PM - 06:00 PM',
] as const

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: { 'Content-Type': 'application/json' },
    ...options,
  })
  if (!response.ok) {
    const text = await response.text()
    throw new Error(text || `Request failed with status ${response.status}`)
  }
  return response.json() as Promise<T>
}

export const receptionApi = {
  getDocuments: () => request<unknown[]>('/documents'),
  createDocument: (body: unknown) =>
    request('/documents', { method: 'POST', body: JSON.stringify(body) }),
  updateDocument: (id: number, body: unknown) =>
    request(`/documents/${id}`, { method: 'PATCH', body: JSON.stringify(body) }),

  getAssessments: () => request<unknown[]>('/assessments'),
  createAssessment: (body: unknown) =>
    request('/assessments', { method: 'POST', body: JSON.stringify(body) }),
  updateAssessment: (id: number, body: unknown) =>
    request(`/assessments/${id}`, { method: 'PATCH', body: JSON.stringify(body) }),

  getAdmissions: () => request<unknown[]>('/admissions'),
  createAdmission: (body: unknown) =>
    request('/admissions', { method: 'POST', body: JSON.stringify(body) }),

  getVisits: () => request<unknown[]>('/visits'),
  updateVisit: (id: number, body: unknown) =>
    request(`/visits/${id}`, { method: 'PATCH', body: JSON.stringify(body) }),

  getRooms: () => request<unknown[]>('/rooms'),
}
