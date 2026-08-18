from functools import partial

import pytest
from integrify.test import pytest_addoption  # noqa: F401
from integrify.test import requires_env as _requires_env

from tests.mocks import *  # noqa: F403

requires_env = partial(_requires_env, 'PAYRIFF_SECRET_KEY')


@pytest.fixture(scope='package')
def payriff_client():
    from integrify.payriff.client import PayriffClientClass

    yield PayriffClientClass()
