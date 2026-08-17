import os
from enum import Enum
from warnings import warn

from integrify.utils import Environment

VERSION = 'v4'
"""Dövlət Gömrük Komitəsinin (DGK) Carriers API versiyası"""

ECUSTOMS_ENV: str = os.getenv('ECUSTOMS_ENV', Environment.TEST.value).strip().lower()
"""İstifadə olunan mühit: `test` və ya `prod`"""

# Naməlum dəyər verilibsə (məs., 'PROD', 'production'), səssizcə TEST-ə düşmək əvəzinə
# xəbərdarlıq edirik — əks halda real bəyannamələr test mühitinə gedər.
if ECUSTOMS_ENV not in (Environment.TEST.value, Environment.PROD.value):
    warn(
        f"ECUSTOMS_ENV='{ECUSTOMS_ENV}' tanınmayan dəyərdir; TEST mühiti istifadə olunacaq. "
        f"Mümkün dəyərlər: '{Environment.TEST.value}', '{Environment.PROD.value}'."
    )
    ECUSTOMS_ENV = Environment.TEST.value

ECUSTOMS_API_KEY: str | None = os.environ.get('ECUSTOMS_API_KEY', None)
"""DGK tərəfindən daşıyıcı şirkətə verilən API açarı (`ApiKey` header-i)"""

ECUSTOMS_LANG: str = os.getenv('ECUSTOMS_LANG', 'az').strip().lower()
"""Cavabların (xüsusilə xəta mesajlarının) dili (`lang` header-i)"""

ECUSTOMS_CUSTOMS_CODE: str | None = os.getenv('ECUSTOMS_CUSTOMS_CODE', None)
"""Gömrük orqanının kodu. Yalnız test mühitindəki köməkçi sorğular üçün lazımdır."""

if ECUSTOMS_API_KEY is None:
    warn(
        'ECUSTOMS_API_KEY environment variable is not set. '
        'Please set it to your E-Customs API key.',
        UserWarning,
    )


class API(str, Enum):
    """Endpoint constant-ları"""

    TEST_BASE_URL = 'https://ecarrier-fbusiness.customs.gov.az:7540'
    PROD_BASE_URL = 'https://ecarrier-fbusiness.customs.gov.az:7545'
    BASE_URL = PROD_BASE_URL if ECUSTOMS_ENV == Environment.PROD.value else TEST_BASE_URL

    PING = '/api/v4/carriers/Ping'

    DECLARE = '/api/v4/carriers'
    DECLARE_COMMERCIAL = '/api/v4/carriers/commercial'
    DECLARE_AZERPOST = '/api/v4/carriers/azerpost'
    REMOVE_DECLARED = '/api/v4/carriers/{tracking_id}'

    GET_COMPANY_DECLARED = '/api/v4/carriers/carriersposts/{offset}/{limit}'
    GET_AIRWAYBILL_PACKAGES = '/api/v4/carriers/airwaybillpackages'
    GET_CUSTOMS_OPERATIONS = '/api/v4/carriers/airwaybilloperations/{airwaybill}'

    GET_USER_DECLARED = '/api/v4/carriers/declarations/{offset}/{limit}'
    GET_USER_DELETED = '/api/v4/carriers/deleteddeclarations/{offset}/{limit}'
    APPROVE_SEARCH = '/api/v4/carriers/approvesearch'

    ADD_TO_BOX = '/api/v4/carriers/addtoboxes'
    CANCEL_ADD_TO_BOX = '/api/v4/carriers/canceladdtoboxes'

    DEPESH = '/api/v4/carriers/depesh'
    CANCEL_DEPESH = '/api/v4/carriers/canceldepesh'

    GOODS_GROUP_LIST = '/api/v4/carriers/goodsgroupslist'

    # Test only
    DECLARE_AS_USER = '/api/v4/addDeclaration'
    UNDECLARE_AS_USER = '/api/v4/deleteDeclaration/{declaration_no}/{doc_no}'


__all__ = [
    'VERSION',
    'ECUSTOMS_ENV',
    'ECUSTOMS_API_KEY',
    'ECUSTOMS_LANG',
    'ECUSTOMS_CUSTOMS_CODE',
    'API',
]
