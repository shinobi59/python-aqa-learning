import logging

logger = logging.getLogger(__name__)

class UsersAPI:
    def __init__(self, base_url, session):
        self.base_url = base_url
        self.session = session

    def get_user(self, user_id):
        url = f"{self.base_url}/users/{user_id}"

        logger.info("GET %s", url)

        response = self.session.get(url, timeout=10)

        logger.debug("Response time: %.3f seconds", response.elapsed.total_seconds())
        logger.info("Response status: %s", response.status_code)

        return response

    def get_posts(self):
        url = f"{self.base_url}/posts"

        logger.info("GET %s", url)

        response = self.session.get(url, timeout=10)

        logger.debug("Response time: %.3f seconds", response.elapsed.total_seconds())
        logger.info("Response status: %s", response.status_code)

        return response

    def get_users(self):
        url = f"{self.base_url}/users"

        logger.info("GET %s", url)

        response = self.session.get(url, timeout=10)

        logger.debug("Response time: %.3f seconds", response.elapsed.total_seconds())
        logger.info("Response status: %s", response.status_code)

        return response

    def create_user(self, payload):
        url = f"{self.base_url}/users"

        logger.info("POST %s", url)

        response = self.session.post(url, json=payload, timeout=10)

        logger.debug("Response time: %.3f seconds", response.elapsed.total_seconds())
        logger.info("Response status: %s", response.status_code)

        return response

    def update_user(self, user_id, payload):
        url = f"{self.base_url}/users/{user_id}"

        logger.info("PATCH %s", url)

        response = self.session.patch(url, json=payload, timeout=10)

        logger.debug("Response time: %.3f seconds", response.elapsed.total_seconds())
        logger.info("Response status: %s", response.status_code)

        return response

    def patch_user(self, user_id, payload):
        url = f"{self.base_url}/users/{user_id}"

        logger.info("PATCH %s", url)

        response = self.session.patch(url, json=payload, timeout=10)

        logger.debug("Response time: %.3f seconds", response.elapsed.total_seconds())
        logger.info("Response status: %s", response.status_code)

        return response

    def delete_user(self, user_id):
        url = f"{self.base_url}/users/{user_id}"

        logger.info("DELETE %s", url)

        response = self.session.delete(url, timeout=10)

        logger.debug("Response time: %.3f seconds", response.elapsed.total_seconds())
        logger.info("Response status: %s", response.status_code)
        return response
