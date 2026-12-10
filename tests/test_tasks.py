def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_read_task(client):
    create_response = client.post(
        "/tasks/",
        json={
            "title": "Estudar FastAPI",
            "description": "Criar primeira API REST",
        },
    )

    assert create_response.status_code == 201

    task = create_response.json()

    assert task["title"] == "Estudar FastAPI"
    assert task["status"] == "pending"

    read_response = client.get(f"/tasks/{task['id']}")

    assert read_response.status_code == 200
    assert read_response.json()["id"] == task["id"]


def test_update_task_status(client):
    created = client.post(
        "/tasks/",
        json={"title": "Escrever testes"},
    ).json()

    response = client.patch(
        f"/tasks/{created['id']}",
        json={"status": "completed"},
    )

    assert response.status_code == 200
    assert response.json()["status"] == "completed"


def test_delete_task(client):
    created = client.post(
        "/tasks/",
        json={"title": "Excluir depois"},
    ).json()

    response = client.delete(f"/tasks/{created['id']}")

    assert response.status_code == 204
    assert client.get(f"/tasks/{created['id']}").status_code == 404


def test_reject_invalid_title(client):
    response = client.post(
        "/tasks/",
        json={"title": "oi"},
    )

    assert response.status_code == 422


def test_reject_blank_title(client):
    response = client.post(
        "/tasks/",
        json={"title": "   "},
    )

    assert response.status_code == 422


def test_reject_null_title_on_update(client):
    created = client.post(
        "/tasks/",
        json={"title": "Tarefa válida"},
    ).json()

    response = client.patch(
        f"/tasks/{created['id']}",
        json={"title": None},
    )

    assert response.status_code == 422


def test_filter_tasks_by_status(client):
    client.post(
        "/tasks/",
        json={"title": "Tarefa pendente"},
    )

    completed = client.post(
        "/tasks/",
        json={"title": "Tarefa concluída"},
    ).json()

    client.patch(
        f"/tasks/{completed['id']}",
        json={"status": "completed"},
    )

    response = client.get("/tasks/?status=completed")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == "Tarefa concluída"


def test_task_pagination(client):
    for i in range(3):
        client.post(
            "/tasks/",
            json={"title": f"Tarefa número {i + 1}"},
        )

    response = client.get("/tasks/?skip=1&limit=1")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == "Tarefa número 2"


def test_reject_invalid_pagination(client):
    response = client.get("/tasks/?skip=-1&limit=0")

    assert response.status_code == 422


def test_task_not_found(client):
    response = client.get("/tasks/9999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Tarefa não encontrada."