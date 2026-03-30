import { priorityColor } from '../../utils/helpers'
import { HiOutlineTrendingUp, HiOutlineClipboardCheck, HiOutlineClock, HiOutlineExclamation } from 'react-icons/hi'

export default function StatsCard({ stats }) {
  if (!stats) return null

  const cards = [
    {
      label: 'Total Tasks',
      value: stats.total,
      icon: <HiOutlineClipboardCheck />,
      color: '#3b82f6',
    },
    {
      label: 'Completed',
      value: stats.by_status?.completed || 0,
      icon: <HiOutlineTrendingUp />,
      color: '#10b981',
    },
    {
      label: 'In Progress',
      value: stats.by_status?.in_progress || 0,
      icon: <HiOutlineClock />,
      color: '#f59e0b',
    },
    {
      label: 'Completion Rate',
      value: `${stats.completion_rate || 0}%`,
      icon: <HiOutlineExclamation />,
      color: '#8b5cf6',
    },
  ]

  return (
    <div className="stats-grid">
      {cards.map((card) => (
        <div className="stat-card" key={card.label} style={{ '--accent': card.color }}>
          <div className="stat-icon" style={{ color: card.color, background: card.color + '18' }}>
            {card.icon}
          </div>
          <div className="stat-info">
            <span className="stat-value">{card.value}</span>
            <span className="stat-label">{card.label}</span>
          </div>
        </div>
      ))}
    </div>
  )
}
