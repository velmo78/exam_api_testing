
from custom_requester.custom_requester import CustomRequester
from config.base_urls import AUTH_BASE_URL

class AuthApi(CustomRequester):
    def __init__(self,session):
        super().__init__(session, AUTH_BASE_URL)

    def registration_user(self, payload, expected_status = 201):
        return self.send_request(method="POST",
                                 endpoint="/register",
                                 json= payload,
                                 expected_status = expected_status)

    def login_user(self,payload, expected_status = 200):
        return self.send_request(method="POST",
                                 endpoint="/login",
                                 json= payload,
                                 expected_status = expected_status)

    def get_info_user(self,expected_status = 200):
        return self.send_request(method="GET",
                                 endpoint="/user/me",
                                 expected_status = expected_status)

    def delete_user(self,user_id, expected_status = 200):
        return self.send_request(method="DELETE",
                                 endpoint=f"/user/{user_id}",
                                 expected_status=expected_status)