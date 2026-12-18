
import { useEffect, useState } from 'react'
import './App.css'

function App() {
  const [backendMessage, setBackendMessage] = useState('Connecting...')
  const [emailText, setEmailText] = useState('')
  const [promptVersion, setPromptVersion] = useState('1')
  const [prediction, setPrediction] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  useEffect(() => {
    fetch('http://127.0.0.1:5000/api/status')
      .then((response) => response.json())
      .then((data) => {
        setBackendMessage(data.message)
      })
      .catch(() => {
        setBackendMessage('Backend connection failed!')
      })
  }, [])

  const handleClassify = async () => {
    if (!emailText.trim()) {
      setError('Please enter a customer email.')
      setPrediction('')
      return
    }

    setLoading(true)
    setError('')
    setPrediction('')

    try {
      const response = await fetch('http://127.0.0.1:5000/api/classify', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          email_text: emailText,
          prompt_version: Number(promptVersion),
        }),
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || data.error || 'Classification failed')
      }

      setPrediction(data.predicted_category)
    } catch (err) {
  if (err.message.includes('503') || err.message.includes('UNAVAILABLE')) {
    setError('Gemini is temporarily busy. Please try again later.')
  } else {
    setError(err.message)
  }
} finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <h1>Model Regression Detection System</h1>

      <h2>Dashboard</h2>

      <p>Backend Status:</p>
      <p>{backendMessage}</p>

      <hr />

      <h2>Email Classification</h2>

      <label>Customer Email:</label>
      <br />

      <textarea
        rows="5"
        cols="50"
        placeholder="Enter customer email here..."
        value={emailText}
        onChange={(e) => setEmailText(e.target.value)}
      />

      <br /><br />

      <label>Select Prompt Version:</label>
      <br />

      <select
        value={promptVersion}
        onChange={(e) => setPromptVersion(e.target.value)}
      >
        <option value="1">Prompt Version 1</option>
        <option value="2">Prompt Version 2</option>
      </select>

      <br /><br />

      <button onClick={handleClassify} disabled={loading}>
        {loading ? 'Classifying...' : 'Classify Email'}
      </button>

      {prediction && (
        <div>
          <h3>Classification Result</h3>
          <p>Predicted Category: {prediction}</p>
          <p>Prompt Version: {promptVersion}</p>
        </div>
      )}

      {error && <p style={{ color: 'red' }}>{error}</p>}
    </div>
  )
}

export default App
