from enum import Enum


class Operation(str, Enum):
    """`create_order`-un `operation` sahəsi üçün mümkün dəyərlər."""

    PURCHASE = 'PURCHASE'
    """Kartdan məbləği dərhal tutur."""

    PRE_AUTH = 'PRE_AUTH'
    """Məbləği kartda bloklayır, dərhal tutmur (bu kitabxana hələ `complete`/capture
    sorğusunu dəstəkləmir — bax `packages/payriff/README.md`)."""


class Language(str, Enum):
    AZ = 'AZ'
    EN = 'EN'
    RU = 'RU'


class PaymentStatus(str, Enum):
    """`get_order_information` cavabındakı `paymentStatus` sahəsi üçün rəsmi
    dokumentasiyada rast gəlinən dəyərlər.

    Rəsmi enum siyahısına istinad edən səhifə (`beta-docs.payriff.com/enum-reference`)
    bu kitabxananın yazıldığı tarixdə mövcud deyildi (DNS resolve olunmurdu), ona görə
    bu siyahı **tam olmaya bilər**. Bu səbəbdən `OrderInformationResponseSchema.payment_status`
    sahəsi bu enum-la deyil, sadə `str` ilə tipləndirilib — naməlum status API cavabını
    parse etməyi pozmasın deyə.
    """

    CREATED = 'CREATED'
    PENDING = 'PENDING'
    PAID = 'PAID'
    APPROVED = 'APPROVED'
    FAILED = 'FAILED'
    DECLINED = 'DECLINED'
    REFUNDED = 'REFUNDED'
    PARTIALLY_REFUNDED = 'PARTIALLY_REFUNDED'


__all__ = ['Operation', 'Language', 'PaymentStatus']
