import React from 'react'
import { Sun, Moon, Bell, Search } from 'lucide-react'

export default function Header({ dark, onToggleDark }) {
  return (
    <header className="header">
      <div className="header-search">
        <Search size={18} />
        <input type="text" placeholder="Search files, reviews..." />
      </div>

      <div className="header-actions">
        <button className="icon-btn" onClick={onToggleDark} title="Toggle theme">
          {dark ? <Sun size={18} /> : <Moon size={18} />}
        </button>
        <button className="icon-btn" title="Notifications">
          <Bell size={18} />
          <span className="badge-dot" />
        </button>
        <div className="avatar" title="Profile">
          <span>AK</span>
        </div>
      </div>
    </header>
  )
}
