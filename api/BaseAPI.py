import logging
import requests

logger = logging.getLogger(__name__)

class BaseAPI:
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