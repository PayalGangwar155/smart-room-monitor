import { useEffect, useState } from 'react'
import { getLatestReading } from './api'

function App() {
  const [reading, setReading] = useState(null)

    useEffect(() => {
    const load = () => getLatestReading().then(setReading).catch(console.error)
    load()
    const timer = setInterval(load, 5000)
    return () => clearInterval(timer)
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
      