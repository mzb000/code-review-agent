import React from 'react'
import { Code2, Bug, Shield, Zap, Activity, FileText } from 'lucide-react'
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts'
import StatCard from '../components/StatCard'

const STORAGE_KEY = 'ai_review_history'

function loadHistory() {
  try { return JSON.parse(localStorage.getItem(STORAGE_KEY) || '[]') } catch { return [] }
}

function computeStats(history) {
  if (!history.length) return null
  const totalIssues = history.reduce((s, r) => s + (r.issues || 0), 0)
  const totalCritical = history.reduce((s, r) => s + (r.critical || 0), 0)
  const avgScore = Math.round(history.reduce((s, r) => s + (r.score || 0), 0) / history.length)

  const langCounts = {}
  history.forEach(r => { langCounts[r.lang] = (langCounts[r.lang] || 0) + 1 })
  const languageData = Object.entries(langCounts)
    .sort((a, b) => b[1] - a[1])
    .slice(0, 6)
    .map(([lang, count]) => ({ lang, count }))

  const dayMap = {}
  const days = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
  history.slice(0, 50).forEach(r => {
    const d = new Date(r.id)
    const key = days[d.getDay()] || 'Unknown'
    if (!dayMap[key]) dayMap[key] = { reviews: 0, issues: 0 }
    dayMap[key].reviews++
    dayMap[key].issues += r.issues || 0
  })
  const weeklyData = days.map(d => ({ day: d, reviews: dayMap[d]?.reviews || 0, issues: dayMap[d]?.issues || 0 }))

  return { totalFiles: history.length, totalIssues, totalCritical, avgScore, languageData, weeklyData }
}

export default function Dashboard() {
  const history = loadHistory()
  const computed = computeStats(history)
  const recentReviews = history.slice(0, 5)

  const stats = computed ? [
    { icon: Code2, label: 'Files Reviewed', value: computed.totalFiles.toLocaleString(), color: '#6366f1', subtitle: 'all time' },
    { icon: Bug, label: 'Issues Found', value: computed.totalIssues.toLocaleString(), color: '#ef4444', subtitle: `${computed.totalCritical} critical` },
    { icon: Shield, label: 'Critical Issues', value: computed.totalCritical.toString(), color: '#f97316', subtitle: 'need attention' },
    { icon: Zap, label: 'Avg Score', value: computed.avgScore.toString(), color: '#22c55e', subtitle: 'across all reviews' },
  ] : [
    { icon: Code2, label: 'Files Reviewed', value: '0', color: '#6366f1', subtitle: 'run a review to start' },
    { icon: Bug, label: 'Issues Found', value: '0', color: '#ef4444', subtitle: '' },
    { icon: Shield, label: 'Critical Issues', value: '0', color: '#f97316', subtitle: '' },
    { icon: Zap, label: 'Avg Score', value: '—', color: '#22c55e', subtitle: '' },
  ]

  const weeklyData = computed?.weeklyData || []
  const languageData = computed?.languageData || []

  return (
    <div className="page dashboard">
      <div className="page-header">
        <div>
          <h1>Dashboard</h1>
          <p className="page-subtitle">Welcome back! Here is your code review overview.</p>
        </div>
        <div className="header-time">
          <Activity size={16} />
          <span>Last 7 days</span>
        </div>
      </div>

      <div className="stats-grid">
        {stats.map((s, i) => <StatCard key={i} {...s} />)}
      </div>

      <div className="charts-grid">
        <div className="card chart-card">
          <div className="card-header">
            <h3>Weekly Activity</h3>
          </div>
          <div className="card-body">
            <ResponsiveContainer width="100%" height={280}>
              <BarChart data={weeklyData}>
                <XAxis dataKey="day" stroke="#666" fontSize={12} />
                <YAxis stroke="#666" fontSize={12} />
                <Tooltip
                  contentStyle={{ background: '#1e1e2e', border: '1px solid #333', borderRadius: 8 }}
                  labelStyle={{ color: '#fff' }}
                />
                <Bar dataKey="reviews" fill="#6366f1" radius={[4, 4, 0, 0]} name="Reviews" />
                <Bar dataKey="issues" fill="#ef4444" radius={[4, 4, 0, 0]} name="Issues" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="card chart-card">
          <div className="card-header">
            <h3>Languages Reviewed</h3>
          </div>
          <div className="card-body">
            <ResponsiveContainer width="100%" height={280}>
              <BarChart data={languageData} layout="vertical">
                <XAxis type="number" stroke="#666" fontSize={12} />
                <YAxis dataKey="lang" type="category" stroke="#666" fontSize={12} width={90} />
                <Tooltip
                  contentStyle={{ background: '#1e1e2e', border: '1px solid #333', borderRadius: 8 }}
                />
                <Bar dataKey="count" fill="#22c55e" radius={[0, 4, 4, 0]} name="Files" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      <div className="card">
        <div className="card-header">
          <h3>Recent Reviews</h3>
          <a href="/history" className="text-btn">View All</a>
        </div>
        <div className="card-body p-0">
          <table className="recent-table">
            <thead>
              <tr>
                <th>File</th>
                <th>Language</th>
                <th>Issues</th>
                <th>Score</th>
                <th>Date</th>
              </tr>
            </thead>
            <tbody>
              {recentReviews.length === 0 ? (
                <tr>
                  <td colSpan="5" style={{ textAlign: 'center', padding: '32px', color: 'var(--text-muted)' }}>
                    No reviews yet — go to Code Review to analyze your first file.
                  </td>
                </tr>
              ) : recentReviews.map((r, i) => (
                <tr key={i}>
                  <td className="file-cell">
                    <FileText size={14} />
                    <span>{r.file}</span>
                  </td>
                  <td><span className="lang-badge">{r.lang}</span></td>
                  <td><span className={`issue-count ${r.issues > 7 ? 'high' : r.issues > 4 ? 'mid' : 'low'}`}>{r.issues}</span></td>
                  <td>
                    <div className="score-bar">
                      <div className="score-fill" style={{ width: `${r.score}%`, background: r.score >= 90 ? '#22c55e' : r.score >= 75 ? '#eab308' : '#ef4444' }} />
                      <span>{r.score}</span>
                    </div>
                  </td>
                  <td className="time-cell">{r.date}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  )
}
