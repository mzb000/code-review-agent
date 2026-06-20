import React from 'react'
import { NavLink } from 'react-router-dom'
import { LayoutDashboard, Code2, Clock, Settings, Github } from 'lucide-react'

const navItems = [
  { to: '/', icon: LayoutDashboard, label: 'Dashboard' },
  { to: '/review', icon: Code2, label: 'Code Review' },
  { to: '/history', icon: Clock, label: 'History' },
  { to: '/settings', icon: Settings, label: 'Settings' },
]

export default function Sidebar() {
  return (
    <aside className="sidebar">
      <div className="sidebar-brand">
        <Code2 size={28} className="brand-icon" />
        <div>
          <span className="brand-name">CodeReview</span>
          <span className="brand-sub">AI Agent</span>
        </div>
      </div>

      <nav className="sidebar-nav">
        {navItems.map(item => (
          <NavLink
            key={item.to}
            to={item.to}
            end={item.to === '/'}
            className={({ isActive }) => `nav-item ${isActive ? 'active' : ''}`}
          >
            <item.icon size={20} />
            <span>{item.label}</span>
          </NavLink>
        ))}
      </nav>

      <div className="sidebar-footer">
        <a href="#" className="nav-item">
          <Github size={20} />
          <span>GitHub</span>
        </a>
        <div className="version-badge">v1.0.0</div>
      </div>
    </aside>
  )
}
