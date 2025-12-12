import json
import os

import requests

from dotenv import load_dotenv
from utils.load_json import load_json

load_dotenv()
BASE_URL = os.getenv("BASE_URL")

class TestPostsAPI:
    def test_get_all_posts(self) -> None:
        response = requests.get(f"{BASE_URL}/posts")
        assert response.status_code == 200
        response_content = json.loads(response.content)
        for post in response_content:
            assert isinstance(post['id'], int)
            assert isinstance(post['userId'], int)
            assert isinstance(post['title'], str)
            assert isinstance(post['body'], str)

    def test_get_post(self) -> None:
        response = requests.get(f"{BASE_URL}/posts/1")
        assert response.status_code == 200
        response_content = json.loads(response.content)
        assert response_content["userId"] == 1
        assert response_content["id"] == 1
        assert response_content["title"] == "sunt aut facere repellat provident occaecati excepturi optio reprehenderit"
        assert response_content["body"] == "quia et suscipit\nsuscipit recusandae consequuntur expedita et cum\nreprehenderit molestiae ut ut quas totam\nnostrum rerum est autem sunt rem eveniet architecto"

    def test_get_nonexistent_post(self) -> None:
        response = requests.get(f"{BASE_URL}/posts/101")
        assert response.status_code == 404

    def test_post_post(self) -> None:
        payload = load_json("post_post.json")
        response = requests.post(f"{BASE_URL}/posts", json=payload)
        assert response.status_code == 201
        post = json.loads(response.content)
        assert post["title"] == payload["title"]
        assert post["body"] == payload["body"]
        assert post["userId"] == payload["userId"]
        assert post["id"] == 101

    def test_patch_post(self) -> None:
        payload = load_json("patch_post.json")
        response = requests.patch(f"{BASE_URL}/posts/1", json=payload)
        assert response.status_code == 200
        post = json.loads(response.content)
        assert post["title"] == payload["title"]
        assert post["id"] == 1

    def test_delete_post(self) -> None:
        response = requests.delete(f"{BASE_URL}/posts/1")
        assert response.status_code == 200
        assert response.json() == {}
