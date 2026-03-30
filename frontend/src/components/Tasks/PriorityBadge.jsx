import { priorityColor } from '../../utils/helpers'

export default function PriorityBadge({ priority, size = 'sm' }) {
  const color = priorityColor(priority)
  return (
    <span
      className={`priority-badge priority-${size}`}
      style={{ '--badge-color': color, background: color + '1a', color }}
    >
      {priority}
    </span>
  )
}
