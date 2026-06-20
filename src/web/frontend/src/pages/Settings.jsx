import React from 'react'
import { Save, Key, Bot, Bell, Sliders, Database } from 'lucide-react'

export default function Settings() {
  const [saved, setSaved] = React.useState(false)
  const [form, setForm] = React.useState({
    provider: 'openai',
    model: 'gpt-4',
    apiKey: '',
    maxLineLength: 120,
    autoFix: false,
    parallelReviews: true,
    formats: ['html', 'json'],
    slackWebhook: '',
    discordWebhook: '',
  })

  const handleSave = () => {
    setSaved(true)
    setTimeout(() => setSaved(false), 2000)
  }

  return (
    <div className="page settings-page">
      <div className="page-header">
        <div>
          <h1>Settings</h1>
          <p className="page-subtitle">Configure the AI Code Review Agent.</p>
        </div>
      </div>

      <div className="settings-grid">
        <div className="card">
          <div className="card-header">
            <Bot size={18} />
            <h3>LLM Configuration</h3>
          </div>
          <div className="card-body">
            <div className="form-group">
              <label>Provider</label>
              <select value={form.provider} onChange={e => setForm(p => ({ ...p, provider: e.target.value }))}>
                <option value="openai">OpenAI</option>
                <option value="anthropic">Anthropic Claude</option>
                <option value="google">Google Gemini</option>
              </select>
            </div>
            <div className="form-group">
              <label>Model</label>
              <select value={form.model} onChange={e => setForm(p => ({ ...p, model: e.target.value }))}>
                <option value="gpt-4">GPT-4</option>
                <option value="gpt-4-turbo">GPT-4 Turbo</option>
                <option value="gpt-3.5-turbo">GPT-3.5 Turbo</option>
                <option value="claude-3-opus">Claude 3 Opus</option>
                <option value="claude-3-sonnet">Claude 3 Sonnet</option>
                <option value="gemini-pro">Gemini Pro</option>
              </select>
            </div>
            <div className="form-group">
              <label>API Key</label>
              <div className="input-with-icon">
                <Key size={16} />
                <input
                  type="password"
                  placeholder="Enter your API key"
                  value={form.apiKey}
                  onChange={e => setForm(p => ({ ...p, apiKey: e.target.value }))}
                />
              </div>
            </div>
          </div>
        </div>

        <div className="card">
          <div className="card-header">
            <Sliders size={18} />
            <h3>Review Settings</h3>
          </div>
          <div className="card-body">
            <div className="form-group">
              <label>Max Line Length</label>
              <input
                type="number"
                value={form.maxLineLength}
                onChange={e => setForm(p => ({ ...p, maxLineLength: +e.target.value }))}
              />
            </div>
            <div className="form-group toggle-group">
              <label>Auto-fix Issues</label>
              <label className="toggle">
                <input type="checkbox" checked={form.autoFix} onChange={e => setForm(p => ({ ...p, autoFix: e.target.checked }))} />
                <span className="slider" />
              </label>
            </div>
            <div className="form-group toggle-group">
              <label>Parallel Reviews</label>
              <label className="toggle">
                <input type="checkbox" checked={form.parallelReviews} onChange={e => setForm(p => ({ ...p, parallelReviews: e.target.checked }))} />
                <span className="slider" />
              </label>
            </div>
            <div className="form-group">
              <label>Report Formats</label>
              <div className="checkbox-group">
                {['console', 'json', 'html', 'sarif'].map(f => (
                  <label key={f} className="checkbox-label">
                    <input
                      type="checkbox"
                      checked={form.formats.includes(f)}
                      onChange={e => {
                        if (e.target.checked) {
                          setForm(p => ({ ...p, formats: [...p.formats, f] }))
                        } else {
                          setForm(p => ({ ...p, formats: p.formats.filter(x => x !== f) }))
                        }
                      }}
                    />
                    <span>{f.charAt(0).toUpperCase() + f.slice(1)}</span>
                  </label>
                ))}
              </div>
            </div>
          </div>
        </div>

        <div className="card">
          <div className="card-header">
            <Bell size={18} />
            <h3>Notifications</h3>
          </div>
          <div className="card-body">
            <div className="form-group">
              <label>Slack Webhook URL</label>
              <input
                type="url"
                placeholder="https://hooks.slack.com/services/..."
                value={form.slackWebhook}
                onChange={e => setForm(p => ({ ...p, slackWebhook: e.target.value }))}
              />
            </div>
            <div className="form-group">
              <label>Discord Webhook URL</label>
              <input
                type="url"
                placeholder="https://discord.com/api/webhooks/..."
                value={form.discordWebhook}
                onChange={e => setForm(p => ({ ...p, discordWebhook: e.target.value }))}
              />
            </div>
          </div>
        </div>
      </div>

      <div className="settings-actions">
        <button className="save-btn" onClick={handleSave}>
          <Save size={18} />
          <span>{saved ? 'Saved!' : 'Save Settings'}</span>
        </button>
      </div>
    </div>
  )
}
