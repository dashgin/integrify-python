from decimal import Decimal

from integrify.payriff import env
from integrify.payriff.schemas.enums import Language, Operation
from integrify.payriff.schemas.utils import BaseSchema
from integrify.schemas import PayloadBaseModel
from pydantic import Field


class CreateOrderRequestSchema(PayloadBaseModel, BaseSchema):
    amount: Decimal
    currency: str
    """ISO valyuta kodu. Rəsmi dokumentasiyada rast gəlinən dəyərlər: `AZN`, `PKR`, `SAR`, `AED`.
    Enum kimi tipləndirilməyib, çünki rəsmi enum siyahısına istinad edən səhifə
    (`beta-docs.payriff.com/enum-reference`) bu kitabxananın yazıldığı tarixdə əlçatan deyildi."""

    language: Language = Language(env.PAYRIFF_INTERFACE_LANG)
    description: str | None = None
    callback_url: str | None = Field(default=env.PAYRIFF_CALLBACK_URL)
    """Ödəniş nəticəsi haqda POST sorğusunun göndəriləcəyi merchant webhook URL-i.

    ⚠️ Payriff bu sorğunu **imzalamır** (heç bir sənədləşdirilmiş signature/HMAC
    mexanizmi yoxdur) — callback-i ödənişin sübutu kimi qəbul etməyin. Yalnız
    "gedib yoxla" siqnalı kimi istifadə edib, əsl statusu həmişə
    `get_order_information()` ilə təsdiqləyin."""

    card_save: bool | None = None
    operation: Operation = Operation.PURCHASE


class GetOrderInformationRequestSchema(PayloadBaseModel):
    URL_PARAM_FIELDS = {'order_id'}

    order_id: str


class RefundRequestSchema(PayloadBaseModel, BaseSchema):
    amount: Decimal
    order_id: str
    refund_reason: str | None = None
