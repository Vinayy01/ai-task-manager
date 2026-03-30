import { useState } from 'react'
import { HiOutlineSparkles } from 'react-icons/hi'

export default function TaskForm({ onSubmit, onAnalyze, initial = null, onCancel }) {
  const [title, setTitle] = useState(initial?.title || '')
  const [description, setDescription] = useState(initial?.description || '')
  const [priority, setPriority] = useState(initial?.priority || 'medium')
  const [status, setStatus] = useState(initial?.status || 'pending')
  const [dueDate, setDueDate] = useState(initial?.due_date?.slice(0, 16) || '')
  const [aiPreview, setAiPreview] = useState(null)
  const [analyzing, setAnalyzing] = useState(false)
  const [submitting, setSubmitting] = useState(false)

  const handleAnalyze = async () => {
    if (!title.trim()) return
    setAnalyzing(true)
    try {
      const result = await onAnalyze(title, description)
      setAiPreview(result)
    } catch (err) {
      console.error('AI analysis failed:', err)
    } finally {
      setAnalyzing(false)
    }
  }

  const applyAiSuggestion = () => {
    if (aiPreview?.priority) {
      setPriority(aiPreview.priority)
    }
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!title.trim()) return
    setSubmitting(true)
    try {
      const data = {
        title: title.trim(),
        description: description.trim(),
        priority,
        status,
      }
      if (dueDate) data.due_date = new Date(dueDate).toISOString()
      await onSubmit(data)
      if (!initial) {
        setTitle('')
        setDescription('')
        setPriority('medium')
        setStatus('pending')
        setDueDate('')
        setAiPreview(null)
      }
    } catch (err) {
      console.error('Submit failed:', err)
    } finally {
      setSubmitting(false)
    }
  }

  return (
    <form onSubmit={handleSubmit} className="task-form">
      <div className="form-group">
        <label htmlFor="task-title">Title</label>
        <input
          id="task-title"
          type="text"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="What needs to be done?"
          required
          maxLength={200}
        />
      </div>

      <div className="form-group">
        <label htmlFor="task-desc">Description</label>
        <textarea
          id="task-desc"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          placeholder="Add details, context, or requirements..."
          rows={3}
          maxLength={5000}
        />
      </div>

      <div className="form-row">
        <div className="form-group">
          <label htmlFor="task-priority">Priority</label>
          <select id="task-priority" value={priority} onChange={(e) => setPriority(e.target.value)}>
            <option value="low">Low</option>
            <option value="medium">Medium</option>
            <option value="high">High</option>
            <option value="critical">Critical</option>
          </select>
        </div>

        <div className="form-group">
          <label htmlFor="task-status">Status</label>
          <select id="task-status" value={status} onChange={(e) => setStatus(e.target.value)}>
            <option value="pending">Pending</option>
            <option value="in_progress">In Progress</option>
            <option value="completed">Completed</option>
          </select>
        </div>

        <div className="form-group">
          <label htmlFor="task-due">Due Date</label>
          <input
            id="task-due"
            type="datetime-local"
            value={dueDate}
            onChange={(e) => setDueDate(e.target.value)}
          />
        </div>
      </div>

      {/* AI Preview */}
      {onAnalyze && (
        <div className="ai-section">
          <button
            type="button"
            className="btn btn-ai"
            onClick={handleAnalyze}
            disabled={analyzing || !title.trim()}
          >
            <HiOutlineSparkles />
            {analyzing ? 'Analyzing...' : 'AI Suggest Priority'}
          </button>

          {aiPreview && (
            <div className="ai-preview">
              <div className="ai-preview-header">
                <HiOutlineSparkles className="ai-icon" />
                <span>AI Suggestion</span>
                <span className="ai-confidence">
                  {Math.round((aiPreview.confidence || 0) * 100)}% confidence
                </span>
              </div>
              <p className="ai-summary">{aiPreview.summary}</p>
              <div className="ai-preview-actions">
                <span className="ai-priority">
                  Suggested: <strong>{aiPreview.priority}</strong>
                </span>
                <button type="button" className="btn btn-sm btn-outline" onClick={applyAiSuggestion}>
                  Apply Suggestion
                </button>
              </div>
              {aiPreview.reasoning && (
                <p className="ai-reasoning">{aiPreview.reasoning}</p>
              )}
            </div>
          )}
        </div>
      )}

      <div className="form-actions">
        {onCancel && (
          <button type="button" className="btn btn-ghost" onClick={onCancel}>
            Cancel
          </button>
        )}
        <button type="submit" className="btn btn-primary" disabled={submitting || !title.trim()}>
          {submitting ? 'Saving...' : initial ? 'Update Task' : 'Create Task'}
        </button>
      </div>
    </form>
  )
}
