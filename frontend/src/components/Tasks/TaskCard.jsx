import { useState } from 'react'
import PriorityBadge from './PriorityBadge'
import TaskForm from './TaskForm'
import { formatDate } from '../../utils/helpers'
import {
  HiOutlineTrash, HiOutlinePencil, HiOutlineSparkles,
  HiOutlineCalendar, HiOutlineChevronDown, HiOutlineChevronUp,
} from 'react-icons/hi'

export default function TaskCard({ task, onUpdate, onDelete, onAiSuggest, onAnalyze }) {
  const [expanded, setExpanded] = useState(false)
  const [editing, setEditing] = useState(false)
  const [suggesting, setSuggesting] = useState(false)

  const handleStatusToggle = () => {
    const nextStatus = task.status === 'completed' ? 'pending'
      : task.status === 'pending' ? 'in_progress' : 'completed'
    onUpdate(task.id, { status: nextStatus })
  }

  const handleAiSuggest = async () => {
    setSuggesting(true)
    try {
      await onAiSuggest(task.id)
    } finally {
      setSuggesting(false)
    }
  }

  const handleEditSubmit = async (data) => {
    await onUpdate(task.id, data)
    setEditing(false)
  }

  if (editing) {
    return (
      <div className="task-card task-card-editing">
        <TaskForm
          initial={task}
          onSubmit={handleEditSubmit}
          onAnalyze={onAnalyze}
          onCancel={() => setEditing(false)}
        />
      </div>
    )
  }

  return (
    <div className={`task-card ${task.status === 'completed' ? 'task-completed' : ''}`}>
      <div className="task-card-header">
        <div className="task-card-left">
          <button
            className={`status-checkbox ${task.status}`}
            onClick={handleStatusToggle}
            title={`Status: ${task.status}`}
          >
            {task.status === 'completed' && '✓'}
            {task.status === 'in_progress' && '◐'}
          </button>
          <div className="task-card-title-group">
            <h3 className="task-title">{task.title}</h3>
            <div className="task-meta">
              <PriorityBadge priority={task.priority} />
              {task.due_date && (
                <span className="task-due">
                  <HiOutlineCalendar /> {formatDate(task.due_date)}
                </span>
              )}
            </div>
          </div>
        </div>

        <div className="task-card-actions">
          <button className="btn-icon btn-ai-sm" onClick={handleAiSuggest} disabled={suggesting} title="AI Suggest">
            <HiOutlineSparkles className={suggesting ? 'spin' : ''} />
          </button>
          <button className="btn-icon" onClick={() => setEditing(true)} title="Edit">
            <HiOutlinePencil />
          </button>
          <button className="btn-icon btn-danger" onClick={() => onDelete(task.id)} title="Delete">
            <HiOutlineTrash />
          </button>
          <button className="btn-icon" onClick={() => setExpanded(!expanded)} title="Details">
            {expanded ? <HiOutlineChevronUp /> : <HiOutlineChevronDown />}
          </button>
        </div>
      </div>

      {expanded && (
        <div className="task-card-body">
          {task.description && <p className="task-description">{task.description}</p>}

          {task.ai_suggested_priority && (
            <div className="ai-suggestion-inline">
              <HiOutlineSparkles className="ai-icon" />
              <span>AI suggests <strong>{task.ai_suggested_priority}</strong> priority</span>
              {task.ai_confidence && (
                <span className="ai-confidence-inline">
                  ({Math.round(task.ai_confidence * 100)}% confident)
                </span>
              )}
            </div>
          )}

          {task.ai_summary && (
            <div className="ai-summary-block">
              <strong>AI Summary:</strong> {task.ai_summary}
            </div>
          )}

          <div className="task-timestamps">
            <span>Created: {formatDate(task.created_at)}</span>
            <span>Updated: {formatDate(task.updated_at)}</span>
          </div>
        </div>
      )}
    </div>
  )
}
