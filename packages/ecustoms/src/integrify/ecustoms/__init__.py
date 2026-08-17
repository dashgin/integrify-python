"""
Dokumentasiya:

AZ: https://ecarrier-fbusiness.customs.gov.az:7540/swagger/index.html

Bu inteqrasiya Azərbaycan Respublikası Dövlət Gömrük Komitəsinin (DGK) daşıyıcı
şirkətlər üçün nəzərdə tutulmuş `Carriers V4` API-si üçündür.
"""

from .client import ECustomsAsyncClient, ECustomsClient, ECustomsClientClass
from .env import VERSION

__all__ = [
    'ECustomsAsyncClient',
    'ECustomsClient',
    'ECustomsClientClass',
    'VERSION',
]
