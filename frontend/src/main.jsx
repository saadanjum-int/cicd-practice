import { useEffect, useState } from 'react'
import { createRoot } from 'react-dom/client'

function App() {
  const [todos, setTodos] = useState([])
  const [title, setTitle] = useState('')
  const [error, setError] = useState('')

  const load = async () => {
    const res = await fetch('/api/todos')
    if (!res.ok) throw new Error('Could not load todos')
    setTodos(await res.json())
  }

  useEffect(() => {
    load().catch((e) => setError(e.message))
  }, [])

  const send = async (url, options) => {
    try {
      const res = await fetch(url, options)
      if (!res.ok) throw new Error('That did not work')
      setError('')
      await load()
      return true
    } catch (e) {
      setError(e.message)
      return false
    }
  }

  const add = async (event) => {
    event.preventDefault()
    const added = await send('/api/todos', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ title }),
    })
    if (added) setTitle('')
  }

  return (
    <main>
      <h1>Todos</h1>
      <form onSubmit={add}>
        <label>
          New todo <input value={title} onChange={(e) => setTitle(e.target.value)} required />
        </label>
        <button>Add</button>
      </form>
      {error && <p role="alert">{error}</p>}
      <ul>
        {todos.map((t) => (
          <li key={t.id}>
            {t.done ? <s>{t.title}</s> : t.title}{' '}
            {!t.done && (
              <button
                aria-label={`Mark ${t.title} done`}
                onClick={() => send(`/api/todos/${t.id}/done`, { method: 'POST' })}
              >
                Done
              </button>
            )}
            <button
              aria-label={`Delete ${t.title}`}
              onClick={() => send(`/api/todos/${t.id}`, { method: 'DELETE' })}
            >
              Delete
            </button>
          </li>
        ))}
      </ul>
    </main>
  )
}

createRoot(document.getElementById('root')).render(<App />)
