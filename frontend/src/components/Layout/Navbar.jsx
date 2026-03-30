import { NavLink, useNavigate } from 'react-router-dom'
import { useAuth } from '../../hooks/useAuth'
import { HiOutlineViewGrid, HiOutlineClipboardList, HiOutlineLogout } from 'react-icons/hi'

export default function Navbar() {
  const { user, logout } = useAuth()
  const navigate = useNavigate()

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  return (
    <nav className="navbar">
      <div className="navbar-brand">
        <span className="navbar-logo">⚡</span>
        <span className="navbar-title">TaskAI</span>
      </div>

      <div className="navbar-links">
        <NavLink to="/dashboard" className={({ isActive }) => `nav-link ${isActive ? 'active' : ''}`}>
          <HiOutlineViewGrid /> Dashboard
        </NavLink>
        <NavLink to="/tasks" className={({ isActive }) => `nav-link ${isActive ? 'active' : ''}`}>
          <HiOutlineClipboardList /> Tasks
        </NavLink>
      </div>

      <div className="navbar-user">
        <span className="navbar-username">{user?.username}</span>
        <button className="btn-icon" onClick={handleLogout} title="Logout">
          <HiOutlineLogout />
        </button>
      </div>
    </nav>
  )
}
