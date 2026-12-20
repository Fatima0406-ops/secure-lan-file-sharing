export async function api(path, options = {}) {
  const opts = { credentials: 'same-origin', ...options }
  if (opts.body && !(opts.body instanceof FormData)) {
    opts.headers = { 'Content-Type': 'application/json', ...(opts.headers || {}) }
    opts.body = JSON.stringify(opts.body)
  }
  const res = await fetch('/api/v1' + path, opts)
  const json = await res.json().catch(() => null)
  return { status: res.status, ok: res.ok, data: json && json.data, error: json && json.error }
}
