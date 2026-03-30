import { useState, useEffect, useCallback } from 'react'
import { tasksAPI } from '../api/client'

export function useTasks() {
  const [tasks, setTasks] = useState([])
  const [stats, setStats] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const [filters, setFilters] = useState({})

  const fetchTasks = useCallback(async (filterParams = filters) => {
    try {
      setLoading(true)
      setError(null)
      const res = await tasksAPI.list(filterParams)
      setTasks(res.data.tasks)
    } catch (err) {
      setError(err.response?.data?.error || 'Failed to load tasks')
    } finally {
      setLoading(false)
    }
  }, [filters])

  const fetchStats = useCallback(async () => {
    try {
      const res = await tasksAPI.stats()
      setStats(res.data)
    } catch (err) {
      console.error('Failed to load stats:', err)
    }
  }, [])

  const createTask = useCallback(async (data) => {
    const res = await tasksAPI.create(data)
    setTasks((prev) => [res.data, ...prev])
    return res.data
  }, [])

  const updateTask = useCallback(async (id, data) => {
    const res = await tasksAPI.update(id, data)
    setTasks((prev) => prev.map((t) => (t.id === id ? res.data : t)))
    return res.data
  }, [])

  const deleteTask = useCallback(async (id) => {
    await tasksAPI.delete(id)
    setTasks((prev) => prev.filter((t) => t.id !== id))
  }, [])

  const aiSuggest = useCallback(async (id) => {
    const res = await tasksAPI.aiSuggest(id)
    // Refresh the single task to get updated AI fields
    const taskRes = await tasksAPI.get(id)
    setTasks((prev) => prev.map((t) => (t.id === id ? taskRes.data : t)))
    return res.data.suggestion
  }, [])

  const aiAnalyze = useCallback(async (title, description) => {
    const res = await tasksAPI.aiAnalyze({ title, description })
    return res.data.analysis
  }, [])

  const applyFilters = useCallback((newFilters) => {
    setFilters(newFilters)
    fetchTasks(newFilters)
  }, [fetchTasks])

  useEffect(() => {
    fetchTasks()
    fetchStats()
  }, [])

  return {
    tasks, stats, loading, error,
    fetchTasks, fetchStats, createTask, updateTask, deleteTask,
    aiSuggest, aiAnalyze, applyFilters, filters,
  }
}
