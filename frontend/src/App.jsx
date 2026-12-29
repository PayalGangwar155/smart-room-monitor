import { useEffect, useState } from 'react'
import { getLatestReading } from './api'

function App() {
  const [reading, setReading] = useState(null)

  useEffect(() => {
    getLatestReading().then(setReading).catch(console.error)
  }, [])

  return (
    <main>
      <header>
        <h1>Smart Room Monitor</h1>
        <p>Live temperature and humidity</p>
      </header>
      <section>
        <h2>Temperature</h2>
        <p>{reading?.temperature ?? '--'} °C</p>
      </section>
            <section>
        <h2>Humidity</h2>
        <p>{reading?.humidity ?? '--'} %</p>
      </section>
    </main>
  )
}

export default App
      