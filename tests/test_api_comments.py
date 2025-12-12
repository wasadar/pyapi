import json
import os

import requests

from dotenv import load_dotenv
from utils.load_json import load_json

load_dotenv()
BASE_URL = os.getenv("BASE_URL")

class TestCommentsAPI:
    def test_get_all_comments(self) -> None:
        response = requests.get(f"{BASE_URL}/comments")
        assert response.status_code == 200
        response_content = json.loads(response.content)
        for post in response_content:
            assert isinstance(post['id'], int)
            assert isinstance(post['postId'], int)
            assert isinstance(post['name'], str)
            assert isinstance(post['body'], str)

    def test_get_comment(self) -> None:
        response = requests.get(f"{BASE_URL}/comments/1")
        assert response.status_code == 200
        response_content = json.loads(response.content)
        assert response_content["postId"] == 1
        assert response_content["id"] == 1
        assert response_content["name"] == "id labore ex et quam laborum"
        assert response_content["body"] == "laudantium enim quasi est quidem magnam voluptate ipsam eos\ntempora quo necessitatibus\ndolor quam autem quasi\nreiciendis et nam sapiente accusantium"

    def test_get_nonexistent_comment(self) -> None:
        response = requests.get(f"{BASE_URL}/comments/501")
        assert response.status_code == 404

    def test_post_comment(self) -> None:
        payload = load_json("post_comment.json")
        response = requests.post(f"{BASE_URL}/comments", json=payload)
        assert response.status_code == 201
        post = json.loads(response.content)
        assert post["name"] == payload["name"]
        assert post["body"] == payload["body"]
        assert post["postId"] == payload["postId"]
        assert post["id"] == 501

    def test_patch_comment(self) -> None:
        payload = load_json("patch_comment.json")
        response = requests.patch(f"{BASE_URL}/comments/1", json=payload)
        assert response.status_code == 200
        post = json.loads(response.content)
        assert post["name"] == payload["name"]
        assert post["id"] == 1

    def test_delete_comment(self) -> None:
        response = requests.delete(f"{BASE_URL}/comments/1")
        assert response.status_code == 200
        assert response.json() == {}
