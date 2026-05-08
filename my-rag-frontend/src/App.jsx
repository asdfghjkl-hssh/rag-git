import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import Sidebar from './components/Sidebar'
import Chat from './pages/Chat'
import Knowledge from './pages/Knowledge'
import History from './pages/History'
import Notes from './pages/Notes'
import './App.css'

export default function App() {
  return (
    <Router>
      <div className="app">
        <Sidebar />
        <div className="main-content">
          <Routes>
            <Route path="/" element={<Chat />} />
            <Route path="/knowledge" element={<Knowledge />} />
            <Route path="/history" element={<History />} />
            <Route path="/notes" element={<Notes />} />
          </Routes>
        </div>
      </div>
    </Router>
  )
}