"""Tests for task endpoints."""

import json


def test_create_task(client, auth_headers):
    """Test creating a task."""
    response = client.post("/api/tasks", headers=auth_headers, json={
        "title": "Fix urgent production bug",
        "description": "The server is crashing on login. Fix ASAP.",
        "priority": "high",
    })
    assert response.status_code == 201
    data = response.get_json()
    assert data["title"] == "Fix urgent production bug"
    assert data["priority"] == "high"
    assert data["ai_suggested_priority"] is not None  # AI should have run


def test_create_task_validation(client, auth_headers):
    """Test creating a task with invalid data fails."""
    response = client.post("/api/tasks", headers=auth_headers, json={
        "title": "",  # empty title
    })
    assert response.status_code == 400


def test_list_tasks(client, auth_headers):
    """Test listing tasks."""
    # Create a couple tasks
    client.post("/api/tasks", headers=auth_headers, json={"title": "Task 1"})
    client.post("/api/tasks", headers=auth_headers, json={"title": "Task 2"})

    response = client.get("/api/tasks", headers=auth_headers)
    assert response.status_code == 200
    data = response.get_json()
    assert data["count"] == 2


def test_list_tasks_with_filter(client, auth_headers):
    """Test filtering tasks by status."""
    client.post("/api/tasks", headers=auth_headers, json={
        "title": "Pending task", "status": "pending"
    })
    client.post("/api/tasks", headers=auth_headers, json={
        "title": "Done task", "status": "completed"
    })

    response = client.get("/api/tasks?status=completed", headers=auth_headers)
    data = response.get_json()
    assert data["count"] == 1
    assert data["tasks"][0]["status"] == "completed"


def test_get_task(client, auth_headers):
    """Test getting a single task."""
    create_resp = client.post("/api/tasks", headers=auth_headers, json={
        "title": "Single task"
    })
    task_id = create_resp.get_json()["id"]

    response = client.get(f"/api/tasks/{task_id}", headers=auth_headers)
    assert response.status_code == 200
    assert response.get_json()["title"] == "Single task"


def test_update_task(client, auth_headers):
    """Test updating a task."""
    create_resp = client.post("/api/tasks", headers=auth_headers, json={
        "title": "Old title"
    })
    task_id = create_resp.get_json()["id"]

    response = client.put(f"/api/tasks/{task_id}", headers=auth_headers, json={
        "title": "New title",
        "status": "in_progress",
    })
    assert response.status_code == 200
    data = response.get_json()
    assert data["title"] == "New title"
    assert data["status"] == "in_progress"


def test_delete_task(client, auth_headers):
    """Test deleting a task."""
    create_resp = client.post("/api/tasks", headers=auth_headers, json={
        "title": "To delete"
    })
    task_id = create_resp.get_json()["id"]

    response = client.delete(f"/api/tasks/{task_id}", headers=auth_headers)
    assert response.status_code == 200

    # Verify deleted
    get_resp = client.get(f"/api/tasks/{task_id}", headers=auth_headers)
    assert get_resp.status_code == 404


def test_task_not_found(client, auth_headers):
    """Test accessing non-existent task returns 404."""
    response = client.get("/api/tasks/9999", headers=auth_headers)
    assert response.status_code == 404


def test_ai_suggest(client, auth_headers):
    """Test AI suggestion endpoint."""
    create_resp = client.post("/api/tasks", headers=auth_headers, json={
        "title": "Emergency server outage",
        "description": "Production server is down. Critical issue, fix immediately.",
    })
    task_id = create_resp.get_json()["id"]

    response = client.post(f"/api/tasks/{task_id}/ai-suggest", headers=auth_headers)
    assert response.status_code == 200
    suggestion = response.get_json()["suggestion"]
    assert suggestion["priority"] in ["low", "medium", "high", "critical"]
    assert 0 <= suggestion["confidence"] <= 1


def test_ai_analyze(client, auth_headers):
    """Test AI text analysis endpoint."""
    response = client.post("/api/tasks/ai-analyze", headers=auth_headers, json={
        "title": "Fix bug by tomorrow",
        "description": "Client reported a login issue. Needs to be done by end of day.",
    })
    assert response.status_code == 200
    analysis = response.get_json()["analysis"]
    assert "priority" in analysis
    assert "confidence" in analysis
    assert "summary" in analysis


def test_stats(client, auth_headers):
    """Test stats endpoint."""
    client.post("/api/tasks", headers=auth_headers, json={
        "title": "Pending", "status": "pending"
    })
    client.post("/api/tasks", headers=auth_headers, json={
        "title": "Done", "status": "completed"
    })

    response = client.get("/api/tasks/stats", headers=auth_headers)
    assert response.status_code == 200
    data = response.get_json()
    assert data["total"] == 2
    assert data["completion_rate"] == 50.0


def test_unauthorized_access(client, db):
    """Test task endpoints require authentication."""
    response = client.get("/api/tasks")
    assert response.status_code == 401
