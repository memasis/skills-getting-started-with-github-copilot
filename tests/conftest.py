from copy import deepcopy

import pytest
from fastapi.testclient import TestClient

from src import app as app_module


@pytest.fixture
def client():
    return TestClient(app_module.app)


@pytest.fixture
def activities(monkeypatch):
    original_activities = deepcopy(app_module.activities)
    test_activities = deepcopy(original_activities)
    monkeypatch.setattr(app_module, "activities", test_activities)
    return test_activities
