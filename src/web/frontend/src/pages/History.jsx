import React from 'react'
import { Search, FileText, ChevronRight, ArrowUpDown, Filter, Trash2 } from 'lucide-react'

const STORAGE_KEY = 'ai_review_history'

function loadHistory() {
  try {
    return JSON.parse(localStorage.getItem(STORAGE_KEY) || '[]')
  } catch { return [] }
}

export default function History() {
  const [history, setHistory] = React.useState(loadHistory)
  const [search, setSearch] = React.useState('')
  const [sortField, setSortField] = React.useState('date')
  const [sortDir, setSortDir] = React.useState('desc')

  const clearHistory = () => {
    if (window.confirm('Clear all review history?')) {
      localStorage.removeItem(STORAGE_KEY)
      setHistory([])
    }
  }

  const filtered = history
    .filter(r => r.file.toLowerCase().includes(search.toLowerCase()))
    .sort((a, b) => {
      const mul = sortDir === 'asc' ? 1 : -1
      if (sortField === 'date') return mul * (new Date(a.date) - new Date(b.date))
      if (sortField === 'score') return mul * (a.score - b.score)
      if (sortField === 'issues') return mul * (a.issues - b.issues)
      return 0
    })

  const toggleSort = (field) => {
    if (sortField === field) {
      setSortDir(d => d === 'asc' ? 'desc' : 'asc')
    } else {
      setSortField(field)
      setSortDir('desc')
    }
  }

  return (
    <div className="page history-page">
      <div className="page-header">
        <div>
          <h1>Review History</h1>
          <p className="page-subtitle">{history.length} reviews stored locally in your browser.</p>
        </div>
        {history.length > 0 && (
          <button className="tool-btn danger-btn" onClick={clearHistory} title="Clear all history">
            <Trash2 size={16} />
            <span>Clear All</span>
          </button>
        )}
      </div>

      <div className="history-toolbar">
        <div className="search-box">
          <Search size={18} />
          <input
            type="text"
            placeholder="Search by filename..."
            value={search}
            onChange={e => setSearch(e.target.value)}
          />
        </div>
        <button className="tool-btn">
          <Filter size={16} />
          <span>Filter</span>
        </button>
      </div>

      <div className="card">
        <div className="card-body p-0">
          <table className="history-table">
            <thead>
              <tr>
                <th className="sortable" onClick={() => toggleSort('file')}>
                  File <ArrowUpDown size={14} />
                </th>
                <th>Language</th>
                <th className="sortable" onClick={() => toggleSort('issues')}>
                  Issues <ArrowUpDown size={14} />
                </th>
                <th>Critical</th>
                <th>High</th>
                <th className="sortable" onClick={() => toggleSort('score')}>
                  Score <ArrowUpDown size={14} />
                </th>
                <th className="sortable" onClick={() => toggleSort('date')}>
                  Date <ArrowUpDown size={14} />
                </th>
                <th></th>
              </tr>
            </thead>
            <tbody>
              {filtered.length === 0 ? (
                <tr>
                  <td colSpan="8" style={{ textAlign: 'center', padding: '40px', color: 'var(--text-muted)' }}>
                    {history.length === 0 ? 'No reviews yet — run a code review to see history here.' : 'No results match your search.'}
                  </td>
                </tr>
              ) : filtered.map(r => (
                <tr key={r.id} className="history-row">
                  <td className="file-cell">
                    <FileText size={14} />
                    <span>{r.file}</span>
                  </td>
                  <td><span className="lang-badge">{r.lang}</span></td>
                  <td><span className={`issue-count ${r.issues > 10 ? 'high' : r.issues > 5 ? 'mid' : 'low'}`}>{r.issues}</span></td>
                  <td><span className={`severity-dot critical ${r.critical > 0 ? 'active' : ''}`}>{r.critical || '-'}</span></td>
                  <td><span className={`severity-dot high ${r.high > 0 ? 'active' : ''}`}>{r.high || '-'}</span></td>
                  <td>
                    <div className="score-bar sm">
                      <div className="score-fill" style={{ width: `${r.score}%`, background: r.score >= 90 ? '#22c55e' : r.score >= 75 ? '#eab308' : '#ef4444' }} />
                      <span>{r.score}</span>
                    </div>
                  </td>
                  <td className="date-cell">{r.date}</td>
                  <td>
                    <button className="icon-btn" title="View details">
                      <ChevronRight size={16} />
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  )
}
