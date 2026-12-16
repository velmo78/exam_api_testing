import pytest
pytestmark = pytest.mark.api

@pytest.mark.smoke
@pytest.mark.positive
def test_get_movies_by_id_without_auth(create_movie, api_manager):
    movie_id = create_movie["id"]

    res = api_manager.movie_api.get_movie_by_id(movie_id=movie_id)
    data = res.json()

    assert data["id"] == movie_id
    assert data["name"] == create_movie["name"]
    assert data["price"] == create_movie["price"]
    assert data["description"] == create_movie["description"]


@pytest.mark.negative
def test_get_non_exist_movie(api_manager):
    res = api_manager.movie_api.get_movie_by_id(movie_id=-1, expected_status=404)
    assert res.json()["error"] == "Not Found"


@pytest.mark.smoke
@pytest.mark.positive
def test_create_movie(super_admin_api_manager, test_movie):
    payload = test_movie
    res_create = super_admin_api_manager.movie_api.create_movie(payload=payload)
    data_create = res_create.json()
    movie_id = data_create["id"]
    try:
        res = super_admin_api_manager.movie_api.get_movie_by_id(movie_id=movie_id)
        data = res.json()

        assert data["id"] == movie_id
        assert data["name"] == payload["name"]
        assert data["price"] == payload["price"]
        assert data["description"] == payload["description"]
    finally:
        super_admin_api_manager.movie_api.delete_movie_by_id(movie_id)


@pytest.mark.negative
def test_create_without_auth(api_manager, test_movie, super_admin_api_manager):
    payload = test_movie

    res = api_manager.movie_api.create_movie(payload=payload, expected_status=401)

    assert res.json()["message"] == "Unauthorized"


@pytest.mark.negative
def test_create_with_role_user(user_api_manager, test_movie):
    payload = test_movie
    res = user_api_manager.movie_api.create_movie(payload=payload, expected_status=403)

    assert res.json()["error"] == "Forbidden"


@pytest.mark.negative
def test_create_with_invalid_params(test_movie, super_admin_api_manager):
    movie = test_movie
    movie.pop('name')

    res = super_admin_api_manager.movie_api.create_movie(payload=movie, expected_status=400)

    assert res.json()['error'] == "Bad Request"


@pytest.mark.negative
def test_create_dublecate_movie(super_admin_api_manager, create_movie):
    first_movie = create_movie
    del first_movie["genre"], first_movie["createdAt"], first_movie["rating"]

    second_movie_res = super_admin_api_manager.movie_api.create_movie(payload=first_movie, expected_status=409)

    assert second_movie_res.json()["error"] == "Conflict"


@pytest.mark.smoke
@pytest.mark.positive
def test_delete_movie(super_admin_api_manager, create_movie):
    movie_id = create_movie["id"]

    res = super_admin_api_manager.movie_api.delete_movie_by_id(movie_id=movie_id)
    assert res.json()["id"] == movie_id

    get_res = super_admin_api_manager.movie_api.get_movie_by_id(movie_id=movie_id, expected_status=404)

    assert get_res.json()["error"] == "Not Found"


@pytest.mark.negative
def test_delete_non_exist_movie(super_admin_api_manager, create_movie):
    movie_id = create_movie["id"]

    delete_res_first = super_admin_api_manager.movie_api.delete_movie_by_id(movie_id=movie_id)
    assert delete_res_first.json()["id"] == movie_id

    delete_res_second = super_admin_api_manager.movie_api.delete_movie_by_id(movie_id=movie_id, expected_status=404)
    assert delete_res_second.json()['error'] == "Not Found"


@pytest.mark.negative
def test_delete_without_auth(api_manager, create_movie):
    movie_id = create_movie["id"]

    res = api_manager.movie_api.delete_movie_by_id(movie_id=movie_id, expected_status=401)

    assert res.json()["message"] == "Unauthorized"


@pytest.mark.negative
def test_delete_with_user_role(user_api_manager, create_movie):
    movie_id = create_movie["id"]

    res = user_api_manager.movie_api.delete_movie_by_id(movie_id=movie_id, expected_status=403)

    assert res.json()["error"] == "Forbidden"


@pytest.mark.smoke
@pytest.mark.positive
def test_update_movie(super_admin_api_manager, create_movie):
    movie = create_movie

    payload = {"price": movie["price"] + 1}
    expected_movie = movie.copy()
    expected_movie.update(payload)

    res = super_admin_api_manager.movie_api.patch_movies_by_id(payload=payload, movie_id=movie["id"])

    assert res.json() == expected_movie

    get_res = super_admin_api_manager.movie_api.get_movie_by_id(movie_id=movie["id"])

    data_get = get_res.json()
    del data_get["reviews"]

    assert data_get == expected_movie


@pytest.mark.negative
def test_update_movie_without_auth(api_manager, create_movie):
    movie = create_movie

    payload = {"price": movie["price"] + 1}

    res = api_manager.movie_api.patch_movies_by_id(payload=payload, movie_id=movie["id"], expected_status=401)

    assert res.json()["message"] == "Unauthorized"


@pytest.mark.negative
def test_update_movie_with_invalid_payload(super_admin_api_manager, create_movie):
    movie = create_movie

    payload = {"price": str(movie["price"])}

    res = super_admin_api_manager.movie_api.patch_movies_by_id(payload=payload, movie_id=movie["id"],
                                                               expected_status=400)

    assert res.json()["error"] == "Bad Request"


@pytest.mark.smoke
@pytest.mark.positive
def test_get_movies(api_manager):
    params = {"pageSize": 10,
              "page": 1
              }
    res = api_manager.movie_api.get_movies(params=params)
    data = res.json()

    assert isinstance(data['movies'], list)
    assert len(data["movies"]) <= params["pageSize"]
    assert data["pageSize"] == params["pageSize"]


@pytest.mark.positive
def test_get_movies_by_price_filter(api_manager):
    params = {
        "pageSize": 10,
        "page": 1,
        "minPrice": 100,
        "maxPrice": 200
    }

    res = api_manager.movie_api.get_movies(params=params)
    movies = res.json()["movies"]
    assert movies, "Список фильмов пуст"

    for movie in movies:
        assert params["minPrice"] <= movie["price"]  <= params["maxPrice"]

@pytest.mark.negative
def test_get_movies_invalid_page(api_manager):
    params ={
        "pageSize": 0,
    }

    res = api_manager.movie_api.get_movies(params=params,expected_status=400)
    assert res.json()["error"] == "Bad Request"

