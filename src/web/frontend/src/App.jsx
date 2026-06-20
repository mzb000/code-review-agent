import React from 'react'
import { Routes, Route } from 'react-router-dom'
import Sidebar from './components/Sidebar'
import Header from './components/Header'
import Dashboard from './pages/Dashboard'
import CodeReview from './pages/CodeReview'
import History from './pages/History'
import Settings from './pages/Settings'

export default function App() {
  const [dark, setDark] = React.useState(true)

  return (
    <div className={`app-layout ${dark ? 'dark' : 'light'}`}>
      <Sidebar />
      <div className="main-area">
        <Header dark={dark} onToggleDark={() => setDark(!dark)} />
        <main className="content">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/review" element={<CodeReview />} />
            <Route path="/history" element={<History />} />
            <Route path="/settings" element={<Settings />} />
          </Routes>
        </main>
      </div>
    </div>
  )
}
