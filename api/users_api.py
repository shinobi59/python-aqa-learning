import logging

import requests

logger = logging.getLogger(__name__)

class UsersAPI:
    def __init__(self, base_url, session):
        self.base_url = base_url
        self.session = session


    def _request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}{endpoint}"

        logger.info("%s %s", method, url)

        try:
            response = self.session.request(
                method=method,
                url=url,
                timeout=10,
                **kwargs
            )

        except requests.exceptions.Timeout:
            logger.error("Request timed out: %s", url)
            raise

        except requests.exceptions.ConnectionError:
            logger.error("Connection error: %s", url)
            raise

        except requests.exceptions.RequestException:
            logger.error("Request failed with exception: %s", url)
            raise

        logger.info("Response status: %s", response.status_code)

        logger.debug(
                "Response time: %.3f seconds",
                response.elapsed.total_seconds()
            )
        return response


    def get_user(self, user_id):
        return self._request("GET", f"/users/{user_id}")

    def get_posts(self):
        return self._request("GET", "/posts")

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
