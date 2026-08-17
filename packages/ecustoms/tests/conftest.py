from functools import partial

import pytest
from integrify.ecustoms.client import ECustomsClientClass
from integrify.test import pytest_addoption  # noqa: F401
from integrify.test import requires_env as _requires_env

from tests.mocks import *  # noqa: F403

requires_env = partial(_requires_env, 'ECUSTOMS_API_KEY')


@pytest.fixture(scope='package')
def ecustoms_client():
    yield ECustomsClientClass()


@pytest.fixture(scope='package')
def ecustoms_dry_client():
    yield ECustomsClientClass(dry=True)
