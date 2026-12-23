from playwright.sync_api import sync_playwright

def test_get_post(api_request):

    response = api_request.get("/posts/1")

    assert response.status == 200

    data = response.json()

    assert data["id"] == 1

def test_create_post(api_request):

    response = api_request.post("/posts", data={"title": "foo", "body": "bar", "userId": 101})

    assert response.status == 201

    data = response.json()

    assert data["userId"] == 101
    assert "id" in data
    assert data["title"] == "foo"
    assert data["body"] == "bar"

def test_update_patch(api_request):

    response = api_request.patch("/posts/1", data={"title": "Updated QA Post"})

    assert response.status == 200

    data = response.json()
    assert data["title"] == "Updated QA Post"
    assert data["id"] == 1
    assert data["userId"] == 1

def test_delete_post(api_request):
    response = api_request.delete("/posts/1")

    assert response.status == 200

def test_create_post_without_title(api_request):
    response = api_request.post(
        "/posts",
        data={
            "body": "Testing missing title",
            "userId": 1
        }
    )

    assert response.status == 201

    data = response.json()
    assert "id" in data
    assert data["body"] == "Testing missing title"
    assert data["userId"] == 1

def test_create_post_without_userId(api_request):
    response = api_request.post(
        "/posts",
        data={
            "title": "Testing missing userId",
            "body": "Testing missing userId"
        }
    )
    assert response.status == 201