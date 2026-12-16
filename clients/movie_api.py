
from custom_requester.custom_requester import CustomRequester
from config.base_urls import MOVIES_BASE_URL


class MovieApi(CustomRequester):
    def __init__(self, session):
        super().__init__(session, MOVIES_BASE_URL)

    def get_movies(self, params, expected_status=200):
        return self.send_request(method="GET",
                                 endpoint="/movies",
                                 params=params,
                                 expected_status=expected_status)

    def create_movie(self, payload, expected_status=201):
        return self.send_request(method="POST",
                                 endpoint="/movies",
                                 json=payload,
                                 expected_status=expected_status)

    def get_movie_by_id(self, movie_id, expected_status=200):
        return self.send_request(method="GET",
                                 endpoint=f"/movies/{movie_id}",
                                 expected_status=expected_status)

    def delete_movie_by_id(self, movie_id, expected_status=200):
        return self.send_request(method="DELETE",
                                 endpoint=f"/movies/{movie_id}",
                                 expected_status=expected_status)

    def patch_movies_by_id(self, movie_id, payload, expected_status=200):
        return self.send_request(method="PATCH",
                                 endpoint=f"/movies/{movie_id}",
                                 json=payload,
                                 expected_status=expected_status)
