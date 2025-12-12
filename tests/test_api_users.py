import json
import os
import re

import requests

from dotenv import load_dotenv
from utils.load_json import load_json

load_dotenv()
BASE_URL = os.getenv("BASE_URL")

class TestUsersAPI:
    def test_get_users(self) -> None:
        response = requests.get(url=f"{BASE_URL}/users")
        assert response.status_code == 200
        response_content = json.loads(response.content)
        pattern_email = re.compile(r'^[^@\s]+@[^@\s]+\.[^@\s]+$')
        pattern_zip = re.compile(r'^\d{5}(-\d{4})?$')
        for user in response_content:
            assert isinstance(user['id'], int)
            assert isinstance(user['name'], str)
            assert isinstance(user['username'], str)
            assert isinstance(user['email'], str)
            assert pattern_email.match(user['email'])

            assert isinstance(user['address'], dict)
            assert isinstance(user['address']['street'], str)
            assert isinstance(user['address']['suite'], str)
            assert isinstance(user['address']['city'], str)
            assert isinstance(user['address']['zipcode'], str)
            assert pattern_zip.match(user['address']['zipcode'])

            assert isinstance(user['address']['geo'], dict)
            assert isinstance(user['address']['geo']['lat'], str)
            assert isinstance(user['address']['geo']['lng'], str)
            lat = float(user['address']['geo']['lat'])
            lng = float(user['address']['geo']['lng'])

            assert -90.0 <= lat <= 90.0
            assert -180.0 <= lng <= 180.0

            assert isinstance(user['phone'], str)
            assert isinstance(user['website'], str)

            assert isinstance(user['company'], dict)
            assert isinstance(user['company']['name'], str)
            assert isinstance(user['company']['catchPhrase'], str)
            assert isinstance(user['company']['bs'], str)

    def test_get_user(self) -> None:
        response = requests.get(url=f"{BASE_URL}/users/1")
        assert response.status_code == 200
        response_content = json.loads(response.content)
        assert response_content["id"] == 1
        assert response_content["name"] == "Leanne Graham"
        assert response_content["username"] == "Bret"
        assert response_content["email"] == "Sincere@april.biz"

        assert response_content["address"]["street"] == "Kulas Light"
        assert response_content["address"]["suite"] == "Apt. 556"
        assert response_content["address"]["city"] == "Gwenborough"
        assert response_content["address"]["zipcode"] == "92998-3874"

        assert response_content["address"]["geo"]["lat"] == "-37.3159"
        assert response_content["address"]["geo"]["lng"] == "81.1496"

        assert response_content["phone"] == "1-770-736-8031 x56442"
        assert response_content["website"] == "hildegard.org"

        assert response_content["company"]["name"] == "Romaguera-Crona"
        assert response_content["company"]["catchPhrase"] == "Multi-layered client-server neural-net"
        assert response_content["company"]["bs"] == "harness real-time e-markets"

    def test_get_nonexistent_user(self) -> None:
        response = requests.get(url=f"{BASE_URL}/users/11")
        assert response.status_code == 404

    def test_post_user(self) -> None:
        payload = load_json("post_user.json")

        response = requests.post(url=f"{BASE_URL}/users", json=payload)
        assert response.status_code == 201

        response_content = json.loads(response.content)

        assert response_content["name"] == payload["name"]
        assert response_content["username"] == payload["username"]
        assert response_content["email"] == payload["email"]
        assert response_content["id"] == 11

    def test_patch_user(self) -> None:
        payload = load_json("patch_user.json")

        response = requests.patch(url=f"{BASE_URL}/users/1", json=payload)
        assert response.status_code == 200

        response_content = json.loads(response.content)

        assert response_content["name"] == payload["name"]
        assert response_content["id"] == 1

    def test_delete_user(self) -> None:
        response = requests.delete(url=f"{BASE_URL}/users/1")
        assert response.status_code == 200

        response_content = json.loads(response.content)
        assert response_content == {}