import os
from enum import Enum
from warnings import warn

VERSION = '0.1.0'

PAYRIFF_SECRET_KEY: str = os.getenv('PAYRIFF_SECRET_KEY', '')

PAYRIFF_INTERFACE_LANG: str = os.getenv('PAYRIFF_INTERFACE_LANG', 'AZ')
PAYRIFF_CALLBACK_URL: str | None = os.getenv('PAYRIFF_CALLBACK_URL')
PAYRIFF_LOGGER_NAME: str = os.getenv('PAYRIFF_LOGGER_NAME', 'payriff')


if not PAYRIFF_SECRET_KEY:  # pragma: no cover
    warn('PAYRIFF_SECRET_KEY mühit dəyişəninə dəyər verməsəniz sorğular çalışmayacaq!')


class API(str, Enum):
    """Endpoint constant-ları.

    Bütün endpoint-lər eyni host-dadır (`api.payriff.com`) — sandbox/production
    fərqi bir base_url seçimi deyil, hesabın Payriff dashboard-dakı vəziyyətidir
    (hər hesab "Development mode"-da başlayır və `4000 0075 4601 2078` test kartı
    ilə sınana bilər).
    """

    BASE_URL = 'https://api.payriff.com'

    ORDERS = '/api/v3/orders'
    GET_ORDER = '/api/v3/orders/{order_id}'
    REFUND = '/api/v3/refund'


__all__ = [
    'VERSION',
    'PAYRIFF_SECRET_KEY',
    'PAYRIFF_INTERFACE_LANG',
    'PAYRIFF_CALLBACK_URL',
    'PAYRIFF_LOGGER_NAME',
    'API',
]
