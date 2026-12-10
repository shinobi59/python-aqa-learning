payload = {
    "title": "Test publication",
    "body": "Created by automated test",
    "userId": 1
}

def test_get_post(posts_api):
    response = posts_api.get_post(1)

    assert response.status_code == 200

    data = response.json()
    assert data['id'] == 1
    assert "title" in data
    assert "body" in data
    assert "userId" in data

def test_get_posts(posts_api):
    response = posts_api.get_posts()

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) == 100

def test_get_user_posts(posts_api):
    response = posts_api.get_user_posts(1)
    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) == 10

    assert all(data["userId"] == 1 for data in data)

def test_create_post(posts_api):
    response = posts_api.create_post(payload)

    assert response.status_code == 201
    post = response.json()

    assert "id" in post
    assert post["title"] == payload["title"]
    assert post["body"] == payload["body"]
    assert post["userId"] == payload["userId"]

def test_unique_post_ids(posts_api):
    response = posts_api.get_posts()

    assert response.status_code == 200
    data = response.json()

    assert len(data) == 100
    unique_post_ids = set([post["id"] for post in data])
    assert len(data) == len(unique_post_ids)

def test_all_posts_have_title(posts_api):
    response = posts_api.get_posts()

    assert response.status_code == 200
    post = response.json()
    assert isinstance(post, list)
    assert post
    assert all(isinstance(post['title'], str) and bool(post['title']) for post in post)

def test_user_has_posts(posts_api):
    response = posts_api.get_posts()

    assert response.status_code == 200
    post = response.json()

    assert any([post['userId'] == 5 for post in post])