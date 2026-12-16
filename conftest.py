import os

import pytest
import requests

from data.movie.movie_data import get_movie_payload
from data.auth.register_data import get_register_payload
from clients.api_manager import ApiManager


@pytest.fixture()
def session():
    with requests.Session() as http_session:
        yield http_session


@pytest.fixture()
def api_manager(session):
    return ApiManager(session)


@pytest.fixture()
def test_user():
    return get_register_payload()

@pytest.fixture()
def test_movie():
    return get_movie_payload()

@pytest.fixture()
def register_user(api_manager, test_user, super_admin_api_manager):

    res = api_manager.auth_api.registration_user(payload=test_user)
    data = res.json()

    user_id = res.json()["id"]
    data["password"] = test_user["password"]

    yield data
    super_admin_api_manager.auth_api.delete_user(user_id=user_id)


@pytest.fixture()
def super_admin_api_manager():
    with requests.Session() as http_session:
        manager = ApiManager(http_session)

        email = os.environ.get("EXAM_ADMIN_EMAIL")
        password = os.environ.get("EXAM_ADMIN_PASSWORD")
        if email and password:
            credentials = {"email": email, "password": password}
        else:
            try:
                from config.credentials import ADMIN_CRED
            except ModuleNotFoundError as error:
                if error.name != "config.credentials":
                    raise
                pytest.fail("Set EXAM_ADMIN_EMAIL and EXAM_ADMIN_PASSWORD before running admin tests.")
            credentials = ADMIN_CRED

        res = manager.auth_api.login_user(payload=credentials)

        token = res.json()["accessToken"]
        http_session.headers.update({"Authorization": f"Bearer {token}"})
        yield manager


@pytest.fixture()
def user_api_manager(register_user):
    with requests.Session() as http_session:
        manager = ApiManager(http_session)
        payload = {
            "email": register_user["email"],
            "password": register_user["password"]
        }

        res = manager.auth_api.login_user(payload=payload)

        token = res.json()["accessToken"]

        http_session.headers.update({
            "Authorization": f"Bearer {token}"
        })

        yield manager

@pytest.fixture()
def create_movie(super_admin_api_manager,test_movie):
    payload = test_movie

    res = super_admin_api_manager.movie_api.create_movie(payload=payload)

    data = res.json()
    movie_id = data["id"]

    yield data

    res_del = super_admin_api_manager.movie_api.delete_movie_by_id(movie_id=movie_id,expected_status=None)
    assert res_del.status_code in (200, 404)
