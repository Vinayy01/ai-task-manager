import { useState } from 'react'
import { useTasks } from '../hooks/useTasks'
import TaskForm from '../components/Tasks/TaskForm'
import TaskList from '../components/Tasks/TaskList'
import { HiOutlinePlus, HiOutlineFilter, HiOutlineSearch } from 'react-icons/hi'

export default function TasksPage() {
  const {
    tasks, loading, error,
    createTask, updateTask, deleteTask, aiSuggest, aiAnalyze, applyFilters,
  } = useTasks()

  const [showForm, setShowForm] = useState(false)
  const [search, setSearch] = useState('')
  const [statusFilter, setStatusFilter] = useState('')
  const [priorityFilter, setPriorityFilter] = useState('')

  const handleCreate = async (data) => {
    await createTask(data)
    setShowForm(false)
  }

  const handleFilter = () => {
    const filters = {}
    if (search.trim()) filters.search = search.trim()
    if (statusFilter) filters.status = statusFilter
    if (priorityFilter) filters.priority = priorityFilter
    applyFilters(filters)
  }

  const clearFilters = () => {
    setSearch('')
    setStatusFilter('')
    setPriorityFilter('')
    applyFilters({})
  }

  return (
    <div className="tasks-page">
      <div className="page-header">
        <div>
          <h1>Task Manager</h1>
          <p className="page-subtitle">Manage and prioritize your tasks with AI assistance</p>
        </div>
        <button className="btn btn-primary" onClick={() => setShowForm(!showForm)}>
          <HiOutlinePlus /> {showForm ? 'Close' : 'New Task'}
        </button>
      </div>

      {showForm && (
        <div className="task-form-container glass-card">
          <h2>Create New Task</h2>
          <TaskForm onSubmit={handleCreate} onAnalyze={aiAnalyze} onCancel={() => setShowForm(false)} />
        </div>
      )}

      {/* Filter Bar */}
      <div className="filter-bar glass-card">
        <div className="filter-search">
          <HiOutlineSearch className="search-icon" />
          <input
            type="text"
            placeholder="Search tasks..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && handleFilter()}
          />
        </div>

        <div className="filter-selects">
          <select value={statusFilter} onChange={(e) => setStatusFilter(e.target.value)}>
            <option value="">All Status</option>
            <option value="pending">Pending</option>
            <option value="in_progress">In Progress</option>
            <option value="completed">Completed</option>
          </select>

          <select value={priorityFilter} onChange={(e) => setPriorityFilter(e.target.value)}>
            <option value="">All Priority</option>
            <option value="low">Low</option>
            <option value="medium">Medium</option>
            <option value="high">High</option>
            <option value="critical">Critical</option>
          </select>

          <button className="btn btn-outline btn-sm" onClick={handleFilter}>
            <HiOutlineFilter /> Filter
          </button>
          <button className="btn btn-ghost btn-sm" onClick={clearFilters}>
            Clear
          </button>
        </div>
      </div>

      {/* Task List */}
      {error && <div className="alert alert-error">{error}</div>}

      {loading ? (
        <div className="loading-state"><div className="spinner" /></div>
      ) : (
        <TaskList
          tasks={tasks}
          onUpdate={updateTask}
          onDelete={deleteTask}
          onAiSuggest={aiSuggest}
          onAnalyze={aiAnalyze}
        />
      )}
    </div>
  )
}
