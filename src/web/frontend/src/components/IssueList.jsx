import React from 'react'
import { AlertTriangle, AlertCircle, Info, ChevronDown, ChevronRight } from 'lucide-react'

const severityConfig = {
  critical: { icon: AlertCircle, color: '#ef4444', bg: '#ef444410' },
  high: { icon: AlertTriangle, color: '#f97316', bg: '#f9731610' },
  medium: { icon: AlertTriangle, color: '#eab308', bg: '#eab30810' },
  low: { icon: Info, color: '#6366f1', bg: '#6366f110' },
  info: { icon: Info, color: '#22c55e', bg: '#22c55e10' },
}

export default function IssueList({ issues = [] }) {
  const [expanded, setExpanded] = React.useState(null)

  if (!issues.length) {
    return <div className="empty-state">No issues found</div>
  }

  return (
    <div className="issue-list">
      {issues.map((issue, idx) => {
        const config = severityConfig[issue.severity] || severityConfig.info
        const Icon = config.icon
        const isExpanded = expanded === idx

        return (
          <div
            key={idx}
            className={`issue-item ${isExpanded ? 'expanded' : ''}`}
            style={{ borderLeftColor: config.color }}
          >
            <button className="issue-header" onClick={() => setExpanded(isExpanded ? null : idx)}>
              <Icon size={16} style={{ color: config.color }} />
              <span className="issue-badge" style={{ background: config.bg, color: config.color }}>
                {issue.severity}
              </span>
              <span className="issue-message">{issue.message}</span>
              <span className="issue-line">Ln {issue.line}</span>
              {isExpanded ? <ChevronDown size={14} /> : <ChevronRight size={14} />}
            </button>

            {isExpanded && (
              <div className="issue-details">
                <div className="detail-row">
                  <span className="detail-label">Rule</span>
                  <code>{issue.rule_id}</code>
                </div>
                <div className="detail-row">
                  <span className="detail-label">Category</span>
                  <span>{issue.category}</span>
                </div>
                {issue.suggestion && (
                  <div className="detail-row">
                    <span className="detail-label">Suggestion</span>
                    <span className="suggestion-text">{issue.suggestion}</span>
                  </div>
                )}
              </div>
            )}
          </div>
        )
      })}
    </div>
  )
}
