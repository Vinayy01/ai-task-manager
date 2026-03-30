import TaskCard from './TaskCard'

export default function TaskList({ tasks, onUpdate, onDelete, onAiSuggest, onAnalyze }) {
  if (!tasks || tasks.length === 0) {
    return (
      <div className="empty-state">
        <span className="empty-icon">📋</span>
        <h3>No tasks yet</h3>
        <p>Create your first task to get started with AI-powered prioritization.</p>
      </div>
    )
  }

  return (
    <div className="task-list">
      {tasks.map((task) => (
        <TaskCard
          key={task.id}
          task={task}
          onUpdate={onUpdate}
          onDelete={onDelete}
          onAiSuggest={onAiSuggest}
          onAnalyze={onAnalyze}
        />
      ))}
    </div>
  )
}
