import { useEffect } from 'react'
import { useTasks } from '../hooks/useTasks'
import { useAuth } from '../hooks/useAuth'
import StatsCard from '../components/Dashboard/StatsCard'
import TaskList from '../components/Tasks/TaskList'
import { HiOutlineSparkles } from 'react-icons/hi'

export default function DashboardPage() {
  const { user } = useAuth()
  const { tasks, stats, fetchStats, fetchTasks, updateTask, deleteTask, aiSuggest, aiAnalyze } = useTasks()

  useEffect(() => {
    fetchStats()
    fetchTasks()
  }, [])

  // Show only recent 5 tasks
  const recentTasks = tasks.slice(0, 5)

  return (
    <div className="dashboard-page">
      <div className="page-header">
        <div>
          <h1>Welcome back, {user?.username} 👋</h1>
          <p className="page-subtitle">Here's your task overview powered by AI</p>
        </div>
      </div>

      <StatsCard stats={stats} />

      <div className="dashboard-section">
        <div className="section-header">
          <h2><HiOutlineSparkles /> Recent Tasks</h2>
        </div>
        <TaskList
          tasks={recentTasks}
          onUpdate={updateTask}
          onDelete={deleteTask}
          onAiSuggest={aiSuggest}
          onAnalyze={aiAnalyze}
        />
      </div>

      {/* Priority Distribution */}
      {stats && stats.total > 0 && (
        <div className="dashboard-section">
          <h2>Priority Distribution</h2>
          <div className="priority-bars">
            {Object.entries(stats.by_priority).map(([level, count]) => (
              <div className="priority-bar-row" key={level}>
                <span className="priority-bar-label">{level}</span>
                <div className="priority-bar-track">
                  <div
                    className={`priority-bar-fill priority-${level}`}
                    style={{ width: `${stats.total ? (count / stats.total) * 100 : 0}%` }}
                  />
                </div>
                <span className="priority-bar-count">{count}</span>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}
