import React from 'react'
import { Shield, Bug, Palette, BookOpen, GitBranch, BarChart3, Star, Zap, Download, FolderOpen, CheckCircle } from 'lucide-react'
import CodeEditor from '../components/CodeEditor'
import IssueList from '../components/IssueList'

const STORAGE_KEY = 'ai_review_history'

function saveReviewToHistory(entry) {
  try {
    const history = JSON.parse(localStorage.getItem(STORAGE_KEY) || '[]')
    history.unshift(entry)
    localStorage.setItem(STORAGE_KEY, JSON.stringify(history.slice(0, 200)))
  } catch {}
}

const API_BASE = '/api'

const analyzerMeta = {
  code_quality: { icon: Star, label: 'Code Quality', color: '#6366f1' },
  security: { icon: Shield, label: 'Security', color: '#ef4444' },
  performance: { icon: Zap, label: 'Performance', color: '#f97316' },
  style: { icon: Palette, label: 'Style', color: '#ec4899' },
  best_practices: { icon: BookOpen, label: 'Best Practices', color: '#22c55e' },
  complexity: { icon: GitBranch, label: 'Complexity', color: '#eab308' },
  dependencies: { icon: BarChart3, label: 'Dependencies', color: '#06b6d4' },
}

function AnalyzerCard({ analyzer, result }) {
  const meta = analyzerMeta[analyzer] || { icon: Bug, label: analyzer, color: '#666' }
  const Icon = meta.icon
  const issues = result?.issues || []
  const score = result?.score ?? 0

  return (
    <div className="analyzer-card">
      <div className="analyzer-header">
        <div className="analyzer-title">
          <Icon size={18} style={{ color: meta.color }} />
          <span>{meta.label}</span>
        </div>
        <div className="analyzer-score" style={{ color: score >= 80 ? '#22c55e' : score >= 60 ? '#eab308' : '#ef4444' }}>
          {score}/100
        </div>
      </div>
      <div className="analyzer-body">
        <div className="analyzer-stat">
          <span className="stat-num">{issues.filter(i => i.severity === 'critical' || i.severity === 'high').length}</span>
          <span className="stat-lbl">Critical/High</span>
        </div>
        <div className="analyzer-stat">
          <span className="stat-num">{issues.length}</span>
          <span className="stat-lbl">Total Issues</span>
        </div>
      </div>
      {issues.length > 0 && <IssueList issues={issues} />}
    </div>
  )
}

export default function CodeReview() {
  const [code, setCode] = React.useState('')
  const [language, setLanguage] = React.useState('python')
  const [filename, setFilename] = React.useState('')
  const [loading, setLoading] = React.useState(false)
  const [results, setResults] = React.useState(null)
  const [activeTab, setActiveTab] = React.useState('all')
  const [projectFiles, setProjectFiles] = React.useState([])
  const [projectProgress, setProjectProgress] = React.useState(null)
  const [error, setError] = React.useState(null)

  const handleReview = async () => {
    if (!code.trim()) return
    setLoading(true)
    setResults(null)
    setError(null)

    try {
      const res = await fetch(`${API_BASE}/review`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ code, language }),
      })
      if (!res.ok) throw new Error(`Server error: ${res.status}`)
      const data = await res.json()
      const reviewResults = data.summary?.results || {}
      setResults(reviewResults)

      const allIssues = Object.values(reviewResults).flatMap(r => r?.issues || [])
      const score = Math.round(
        Object.values(reviewResults)
          .filter(r => r && typeof r.score === 'number')
          .reduce((s, r, _, a) => s + r.score / a.length, 0)
      )

      saveReviewToHistory({
        id: Date.now(),
        file: filename || 'Pasted Code',
        lang: language.charAt(0).toUpperCase() + language.slice(1),
        issues: allIssues.length,
        score,
        date: new Date().toLocaleString(),
        critical: allIssues.filter(i => i.severity === 'critical').length,
        high: allIssues.filter(i => i.severity === 'high').length,
      })
    } catch (err) {
      setError(err.message)
      console.error('Review failed:', err)
    } finally {
      setLoading(false)
    }
  }

  const handleProjectUpload = async (files) => {
    if (!files.length) return
    setProjectFiles(files)
    setResults(null)
    setError(null)

    const allResults = {}
    let done = 0

    for (const file of files) {
      const filePath = file.webkitRelativePath || file.name
      setProjectProgress({ done, total: files.length, current: filePath })
      try {
        const text = await file.text()
        const ext = file.name.split('.').pop()
        const langMap = { py: 'python', js: 'javascript', ts: 'typescript', java: 'java', go: 'go', rs: 'rust', cpp: 'cpp', cs: 'csharp' }
        const lang = langMap[ext] || 'python'

        const res = await fetch(`${API_BASE}/review`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ code: text, language: lang, filename: filePath }),
        })
        if (res.ok) {
          const data = await res.json()
          allResults[filePath] = { lang, results: data.summary?.results || {}, issues: data.issues_count, score: data.score }

          const fileIssues = Object.values(data.summary?.results || {}).flatMap(r => r?.issues || [])
          saveReviewToHistory({
            id: Date.now() + done,
            file: filePath,
            lang: lang.charAt(0).toUpperCase() + lang.slice(1),
            issues: fileIssues.length,
            score: Math.round(data.score || 0),
            date: new Date().toLocaleString(),
            critical: fileIssues.filter(i => i.severity === 'critical').length,
            high: fileIssues.filter(i => i.severity === 'high').length,
          })
        }
      } catch {}
      done++
    }

    setProjectProgress(null)
    setResults({ _project: true, files: allResults })
  }

  const downloadReport = () => {
    const blob = new Blob([JSON.stringify(results, null, 2)], { type: 'application/json' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `review-${filename || 'code'}-${Date.now()}.json`
    a.click()
    URL.revokeObjectURL(url)
  }

  const isProject = results?._project
  const singleResults = isProject ? null : results
  const allIssues = singleResults ? Object.values(singleResults).flatMap(r => r?.issues || []) : []
  const analyzerNames = singleResults ? Object.keys(singleResults).filter(k => k !== 'ai_review' && k !== '_project') : []
  const tabs = ['all', ...analyzerNames]

  const getFilteredResults = () => {
    if (!singleResults) return {}
    if (activeTab === 'all') return singleResults
    return { [activeTab]: singleResults[activeTab] }
  }

  return (
    <div className="page code-review-page">
      <div className="page-header">
        <div>
          <h1>Code Review</h1>
          <p className="page-subtitle">Paste code, upload a file, or upload your entire project folder.</p>
        </div>
        {results && (
          <button className="tool-btn" onClick={downloadReport} title="Download JSON report">
            <Download size={16} />
            <span>Export Report</span>
          </button>
        )}
      </div>

      <div className="review-layout">
        <div className="review-editor-section">
          <CodeEditor
            code={code}
            language={language}
            onChange={setCode}
            onLanguageChange={setLanguage}
            onFilenameChange={setFilename}
            onReview={handleReview}
            onProjectUpload={handleProjectUpload}
            loading={loading || !!projectProgress}
          />
        </div>

        <div className="review-results-section">
          {!results && !loading && !projectProgress && (
            <div className="empty-results">
              <Bug size={48} />
              <h3>No Review Yet</h3>
              <p>Submit code or upload a project to see analysis results.</p>
            </div>
          )}

          {error && (
            <div className="error-banner">
              <span>Error: {error}</span>
              <span style={{ color: 'var(--text-muted)', fontSize: '0.8rem' }}> — Is the backend running on port 8000?</span>
            </div>
          )}

          {(loading || projectProgress) && (
            <div className="loading-results">
              <div className="spinner-lg" />
              {projectProgress ? (
                <>
                  <h3>Reviewing project files...</h3>
                  <p>{projectProgress.done}/{projectProgress.total} — {projectProgress.current}</p>
                  <div className="progress-bar">
                    <div className="progress-fill" style={{ width: `${(projectProgress.done / projectProgress.total) * 100}%` }} />
                  </div>
                </>
              ) : (
                <>
                  <h3>Analyzing your code...</h3>
                  <p>Running 7 analysis modules with AI review</p>
                </>
              )}
            </div>
          )}

          {isProject && results.files && (
            <div className="results-container">
              <div className="project-summary-header">
                <FolderOpen size={20} />
                <span>Project Analysis — {Object.keys(results.files).length} files reviewed</span>
              </div>
              {Object.entries(results.files).map(([fname, fdata]) => {
                const fIssues = Object.values(fdata.results).flatMap(r => r?.issues || [])
                return (
                  <div key={fname} className="project-file-card">
                    <div className="project-file-header">
                      <span className="project-filename">{fname}</span>
                      <span className="lang-badge">{fdata.lang}</span>
                      <span className={`issue-count ${fIssues.length > 10 ? 'high' : fIssues.length > 5 ? 'mid' : 'low'}`}>{fIssues.length} issues</span>
                      <span className="project-score" style={{ color: fdata.score >= 80 ? 'var(--success)' : fdata.score >= 60 ? 'var(--warning)' : 'var(--danger)' }}>
                        Score: {Math.round(fdata.score || 0)}
                      </span>
                    </div>
                    {fIssues.length > 0 && (
                      <IssueList issues={fIssues.slice(0, 5)} />
                    )}
                  </div>
                )
              })}
            </div>
          )}

          {singleResults && (
            <div className="results-container">
              <div className="results-summary">
                <div className="summary-stat total">
                  <span className="num">{allIssues.length}</span>
                  <span className="lbl">Issues</span>
                </div>
                <div className="summary-stat critical">
                  <span className="num">{allIssues.filter(i => i.severity === 'critical').length}</span>
                  <span className="lbl">Critical</span>
                </div>
                <div className="summary-stat high">
                  <span className="num">{allIssues.filter(i => i.severity === 'high').length}</span>
                  <span className="lbl">High</span>
                </div>
                <div className="summary-stat medium">
                  <span className="num">{allIssues.filter(i => i.severity === 'medium').length}</span>
                  <span className="lbl">Medium</span>
                </div>
                <div className="summary-stat low">
                  <span className="num">{allIssues.filter(i => i.severity === 'low' || i.severity === 'info').length}</span>
                  <span className="lbl">Low/Info</span>
                </div>
              </div>

              {singleResults.ai_review && (
                <div className="ai-review-card">
                  <div className="ai-review-header">
                    <Star size={18} />
                    <span>AI Review</span>
                  </div>
                  <div className="ai-review-content">
                    {singleResults.ai_review.review}
                  </div>
                </div>
              )}

              {allIssues.length === 0 && (
                <div className="clean-code-banner">
                  <CheckCircle size={20} />
                  <span>No issues found — clean code!</span>
                </div>
              )}

              <div className="analyzer-tabs">
                {tabs.map(tab => (
                  <button
                    key={tab}
                    className={`tab-btn ${activeTab === tab ? 'active' : ''}`}
                    onClick={() => setActiveTab(tab)}
                  >
                    {tab === 'all' ? 'All' : (analyzerMeta[tab]?.label || tab)}
                  </button>
                ))}
              </div>

              <div className="analyzer-results">
                {Object.entries(getFilteredResults()).map(([name, result]) => (
                  name !== 'ai_review' && result && (
                    <AnalyzerCard key={name} analyzer={name} result={result} />
                  )
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
