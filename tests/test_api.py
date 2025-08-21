import pytest
import json
from app import app, records


@pytest.fixture
def client():
    with app.test_client() as client:
        yield client


def test_get_songs_default_pagination(client):
    resp = client.get("/songs")
    data = resp.get_json()
    assert resp.status_code == 200
    assert "songs" in data
    assert data["page"] == 1
    assert data["per_page"] == 10


def test_get_songs_with_pagination(client):
    resp = client.get("/songs?page=2&per_page=2")
    data = resp.get_json()
    assert resp.status_code == 200
    assert data["page"] == 2
    assert data["per_page"] == 2
    assert len(data["songs"]) == 2


def test_get_song_by_title_found(client):
    title = records[0]["title"]
    resp = client.get(f"/songs/title/{title}")
    data = resp.get_json()
    assert resp.status_code == 200
    assert data["title"].lower() == title.lower()


def test_get_song_by_title_not_found(client):
    resp = client.get("/songs/title/NonExistentSong")
    data = resp.get_json()
    assert resp.status_code == 404
    assert "error" in data


def test_rate_song_success(client):
    song_id = records[0]["id"]
    resp = client.post(
        f"/songs/{song_id}/rating",
        data=json.dumps({"rating": 4}),
        content_type="application/json",
    )
    data = resp.get_json()
    assert resp.status_code == 200
    assert data["message"] == "Rating updated"
    assert data["song"]["rating"] == 4


def test_rate_song_invalid_id(client):
    resp = client.post(
        "/songs/invalid_id/rating",
        data=json.dumps({"rating": 4}),
        content_type="application/json",
    )
    data = resp.get_json()
    assert resp.status_code == 404
    assert "error" in data


def test_rate_song_invalid_rating(client):
    song_id = records[0]["id"]
    resp = client.post(
        f"/songs/{song_id}/rating",
        data=json.dumps({"rating": 10}),
        content_type="application/json",
    )
    data = resp.get_json()
    assert resp.status_code == 400
    assert "error" in data
