from decimal import Decimal
from typing import Generic

from integrify.payriff.schemas.utils import BaseSchema
from integrify.schemas import _ResponseT


class PayriffEnvelopeSchema(BaseSchema, Generic[_ResponseT]):
    """Payriff-in bütün endpoint-lərinin ortaq cavab zərfi.

    Uğurlu sorğuda `code == "00000"` və `payload` doludur; xəta halında `payload`
    boşdur və xəta `message`-də təsvir olunur (məs. `01000` — "Application already
    in Review"). HTTP status kodu (200/400) da uğur/xətanı əks etdirir, ona görə
    `APIResponse.ok` (httpx-in `is_success`-i) əlavə override olmadan etibarlıdır.
    """

    code: str
    message: str | None = None
    route: str | None = None
    internal_message: str | None = None
    response_id: str | None = None
    payload: _ResponseT | None = None


class CreateOrderPayloadSchema(BaseSchema):
    order_id: str
    session_id: str | None = None
    payment_url: str
    transaction_id: int | str


class CardDetailsSchema(BaseSchema):
    masked_pan: str | None = None
    brand: str | None = None
    card_holder_name: str | None = None


class InstallmentInfoSchema(BaseSchema):
    type: str | None = None
    period: str | None = None


class TransactionSchema(BaseSchema):
    uuid: str | None = None
    created_date: str | None = None
    status: str | None = None
    channel: str | None = None
    channel_type: str | None = None
    request_rrn: str | None = None
    response_rrn: str | None = None
    pan: str | None = None
    payment_way: str | None = None
    card_details: CardDetailsSchema | None = None
    merchant_category: str | None = None
    installment: InstallmentInfoSchema | None = None


class OrderInformationPayloadSchema(BaseSchema):
    order_id: str
    session_id: str | None = None
    amount: Decimal
    currency_type: str
    merchant_name: str | None = None
    commission_rate: Decimal | None = None
    operation_type: str
    payment_status: str
    """Bax `integrify.payriff.schemas.enums.PaymentStatus` — bu sahə qəsdən `str`-dir,
    çünki rəsmi enum siyahısı bu kitabxananın yazıldığı tarixdə əlçatan deyildi."""

    auto: bool | None = None
    created_date: str | None = None
    description: str | None = None
    transactions: list[TransactionSchema] = []


class RefundPayloadSchema(BaseSchema):
    """Refund/reverse sorğusunun uğurlu cavabında `payload` boş olur — nəticə
    yalnız zərfin `code`/`message` sahələrindədir."""
