import pytest
import requests
import logging

from api.posts_api import PostsAPI
from api.users_api import UsersAPI

logger = logging.getLogger(__name__)

@pytest.fixture
def base_url():
    return "https://jsonplaceholder.typicode.com"


@pytest.fixture(scope="module")
def api_session():
    logger.info("Create session")
    session = requests.Session()

    yield session

    logger.info("Close session")
    session.close()

@pytest.fixture
def users_api(base_url, api_session):
    return UsersAPI(base_url, api_session)

@pytest.fixture
def posts_api(base_url, api_session):
    return PostsAPI(base_url, api_session)