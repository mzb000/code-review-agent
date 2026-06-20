import React from 'react'
import { Play, Upload, Copy, Check, Trash2, FolderOpen } from 'lucide-react'

const LANGUAGES = [
  { id: 'python', label: 'Python' },
  { id: 'javascript', label: 'JavaScript' },
  { id: 'typescript', label: 'TypeScript' },
  { id: 'java', label: 'Java' },
  { id: 'go', label: 'Go' },
  { id: 'rust', label: 'Rust' },
  { id: 'cpp', label: 'C++' },
]

const SAMPLES = {
  python: `def calculate_total(items):
    total = 0
    for i in range(len(items)):
        total += items[i]
    return total

API_KEY = "sk-1234567890abcdef"

class UserManager:
    def __init__(self):
        self.users = []

    def add_user(self, user):
        self.users.append(user)

    def get_user(self, user_id):
        for user in self.users:
            if user.id == user_id:
                return user
        return None`,

  javascript: `function processData(data) {
    var result = [];
    for (var i = 0; i < data.length; i++) {
        result.push(data[i] * 2);
    }
    return result;
}

const API_KEY = "sk-test-key-12345";

class DataStore {
    constructor() {
        this.items = [];
    }
}`,
}

const PROJECT_EXTS = new Set(['py', 'js', 'ts', 'tsx', 'jsx', 'java', 'go', 'rs', 'cpp', 'cs'])

export default function CodeEditor({ code, language, onChange, onLanguageChange, onFilenameChange, onReview, onProjectUpload, loading }) {
  const fileInputRef = React.useRef(null)
  const projectInputRef = React.useRef(null)
  const [copied, setCopied] = React.useState(false)

  const handleFileUpload = (e) => {
    const file = e.target.files?.[0]
    if (!file) return
    const reader = new FileReader()
    reader.onload = (ev) => onChange(ev.target.result)
    reader.readAsText(file)

    const ext = file.name.split('.').pop().toLowerCase()
    const langMap = {
      py: 'python', js: 'javascript', ts: 'typescript', tsx: 'typescript',
      jsx: 'javascript', java: 'java', go: 'go', rs: 'rust', cpp: 'cpp', cs: 'csharp',
    }
    if (langMap[ext]) onLanguageChange(langMap[ext])
    if (onFilenameChange) onFilenameChange(file.name)
    e.target.value = ''
  }

  const handleProjectUpload = (e) => {
    const allFiles = Array.from(e.target.files || [])
    const files = allFiles.filter(f => {
      const ext = f.name.split('.').pop().toLowerCase()
      const path = f.webkitRelativePath || f.name
      const skip = path.includes('node_modules') || path.includes('__pycache__') || path.includes('.git/') || path.includes('venv/') || path.includes('.venv/')
      return PROJECT_EXTS.has(ext) && !skip
    })
    if (files.length && onProjectUpload) onProjectUpload(files)
    e.target.value = ''
  }

  const handleCopy = async () => {
    await navigator.clipboard.writeText(code)
    setCopied(true)
    setTimeout(() => setCopied(false), 2000)
  }

  const loadSample = () => {
    onChange(SAMPLES[language] || SAMPLES.python)
  }

  return (
    <div className="code-editor">
      <div className="editor-toolbar">
        <div className="toolbar-left">
          <select
            className="lang-select"
            value={language}
            onChange={e => onLanguageChange(e.target.value)}
          >
            {LANGUAGES.map(l => (
              <option key={l.id} value={l.id}>{l.label}</option>
            ))}
          </select>
          <button className="tool-btn" title="Upload a single file" onClick={() => fileInputRef.current?.click()}>
            <Upload size={16} />
            <span>File</span>
          </button>
          <input
            ref={fileInputRef}
            type="file"
            hidden
            accept=".py,.js,.ts,.tsx,.jsx,.java,.go,.rs,.cpp,.cs"
            onChange={handleFileUpload}
          />
          <button className="tool-btn project-btn" title="Upload entire project folder" onClick={() => projectInputRef.current?.click()}>
            <FolderOpen size={16} />
            <span>Project</span>
          </button>
          {/* eslint-disable-next-line react/no-unknown-property */}
          <input
            ref={projectInputRef}
            type="file"
            hidden
            multiple
            webkitdirectory=""
            directory=""
            onChange={handleProjectUpload}
          />
          <button className="tool-btn" title="Load sample code" onClick={loadSample}>
            Sample
          </button>
        </div>
        <div className="toolbar-right">
          <button className="tool-btn" onClick={handleCopy} title="Copy code">
            {copied ? <Check size={16} /> : <Copy size={16} />}
          </button>
          <button className="tool-btn" onClick={() => onChange('')} title="Clear">
            <Trash2 size={16} />
          </button>
        </div>
      </div>

      <div className="editor-body">
        <textarea
          className="code-textarea"
          value={code}
          onChange={e => onChange(e.target.value)}
          placeholder="Paste your code here, upload a file, or load a sample..."
          spellCheck={false}
        />
        <div className="line-numbers">
          {(code || ' ').split('\n').map((_, i) => (
            <div key={i}>{i + 1}</div>
          ))}
        </div>
      </div>

      <div className="editor-footer">
        <span className="editor-meta">
          {code.split('\n').length} lines | {code.length} chars
        </span>
        <button
          className="review-btn"
          onClick={onReview}
          disabled={!code.trim() || loading}
        >
          {loading ? (
            <><span className="spinner" /> Analyzing...</>
          ) : (
            <><Play size={18} /> Run Review</>
          )}
        </button>
      </div>
    </div>
  )
}
