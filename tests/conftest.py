import pytest
from pathlib import Path


@pytest.fixture
def sample_python_code():
    return """
def calculate_total(items):
    total = 0
    for i in range(len(items)):
        total += items[i]
    return total

API_KEY = "sk-1234567890abcdef"

class UserManager:
    def __init__(self):
        self.users = []

    def add_user(self, user):
        self.users.append(user)

    def get_user(self, user_id):
        for user in self.users:
            if user.id == user_id:
                return user
        return None
"""


@pytest.fixture
def sample_js_code():
    return """
function processData(data) {
    var result = [];
    for (var i = 0; i < data.length; i++) {
        result.push(data[i] * 2);
    }
    return result;
}

const API_KEY = "sk-test-key-12345";

class DataStore {
    constructor() {
        this.items = [];
    }
}
"""


@pytest.fixture
def temp_review_dir(tmp_path: Path) -> Path:
    review_dir = tmp_path / "reviews"
    review_dir.mkdir()
    return review_dir
