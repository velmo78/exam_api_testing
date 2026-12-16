from requests import Session

from clients.auth_api import AuthApi
from clients.movie_api import MovieApi

class ApiManager:
    def __init__(self,session):
        self.auth_api = AuthApi(session)
        self.movie_api = MovieApi(session)