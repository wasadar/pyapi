# API Tests for JSONPlaceholder

This is a Python test suite for verifying the REST API of [JSONPlaceholder](https://jsonplaceholder.typicode.com/) using `pytest` written for learning it,

The tests cover the following entities:

* Users
* Posts
* Comments

## Project Structure
project/
├─ tests/
│ ├─ .env
│ ├─ test_api_comments.py
│ ├─ test_api_posts.py
│ ├─ test_api_users.py
│ └─ init.py
├─ test-data/
│ ├─ patch_comment.json
│ └─ patch_post.json
│ ├─ patch_user.json
│ └─ post_comment.json
│ ├─ post_post.json
│ └─ post_user.json
├─ utils/
│ ├─ init.py
│ └─ load_json.py # helper function to load JSON
├─ .gitignore
├─ requirements.txt
└─ README.md

## Setup

1. Make sure you have **Python 3.10+** installed.
2. Install dependencies globally:
```pip install requests python-dotenv pytest```

## Running Tests

### Run all tests:
```python -m pytest```

### Run a single test file:
```python -m pytest -v tests/test_api.py```