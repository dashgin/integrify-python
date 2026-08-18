"""
Dokumentasiya: https://docs.payriff.com/

Qeyd: rəsmi API-reference domeni kimi göstərilən `beta-docs.payriff.com` bu
kitabxananın yazıldığı tarixdə DNS resolve olunmurdu — yuxarıdakı `docs.payriff.com`
əlçatan olan yeganə mənbədir.
"""

from .client import PayriffAsyncRequest, PayriffClientClass, PayriffRequest
from .env import VERSION

__all__ = ['PayriffAsyncRequest', 'PayriffClientClass', 'PayriffRequest', 'VERSION']
