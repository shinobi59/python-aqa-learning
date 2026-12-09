import logging
from api.BaseAPI import BaseAPI

logger = logging.getLogger(__name__)

class UsersAPI(BaseAPI):
    def get_user(self, user_id):
        return self._request("GET", f"/users/{user_id}")

    def get_users(self):
        return self._request("GET", "/users")

    def create_user(self, payload):
        return self._request("POST", "/users", json=payload)

    def update_user(self, user_id, payload):
        return self._request("PUT", f"/users/{user_id}", json=payload)

    def patch_user(self, user_id, payload):
        return self._request("PATCH", f"/users/{user_id}", json=payload)

    def delete_user(self, user_id):
        return self._request("DELETE", f"/users/{user_id}")
