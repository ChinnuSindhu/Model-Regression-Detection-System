import { useEffect, useState } from 'react'
import './App.css'

function App() {
  const [backendMessage, setBackendMessage] = useState('Connecting...')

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

  return (
    <div>
      <h1>Model Regression Detection System</h1>
      <h2>Dashboard</h2>

      <p>Backend Status:</p>
      <p>{backendMessage}</p>
    </div>
  )
}

export default App