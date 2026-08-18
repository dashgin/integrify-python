from collections.abc import Coroutine
from decimal import Decimal
from typing import TYPE_CHECKING, Any, Generic, overload
from typing import SupportsFloat as Numeric

from integrify.api import APIClient, _Async, _Mode, _Sync
from integrify.payriff import env
from integrify.payriff.handlers import (
    CreateOrderPayloadHandler,
    GetOrderInformationPayloadHandler,
    RefundPayloadHandler,
)
from integrify.payriff.schemas.enums import Language, Operation
from integrify.payriff.schemas.response import (
    CreateOrderPayloadSchema,
    OrderInformationPayloadSchema,
    PayriffEnvelopeSchema,
    RefundPayloadSchema,
)
from integrify.schemas import APIResponse
from integrify.utils import UNSET, Unset

__all__ = ['PayriffAsyncRequest', 'PayriffClientClass', 'PayriffRequest']


class PayriffClientClass(APIClient, Generic[_Mode]):
    """Payriff sorğular üçün baza class"""

    def __init__(
        self,
        name='Payriff',
        base_url: str | None = env.API.BASE_URL,
        default_handler=None,
        sync: bool = True,
        dry: bool = False,
    ):
        super().__init__(name, base_url, default_handler, sync, dry)

        self.add_url('create_order', env.API.ORDERS, verb='POST')
        self.add_handler('create_order', CreateOrderPayloadHandler)

        self.add_url('get_order_information', env.API.GET_ORDER, verb='GET')
        self.add_handler('get_order_information', GetOrderInformationPayloadHandler)

        self.add_url('refund', env.API.REFUND, verb='POST')
        self.add_handler('refund', RefundPayloadHandler)

    if TYPE_CHECKING:
        # pylint: disable=missing-function-docstring,unused-argument

        @overload
        def create_order(
            self: 'PayriffClientClass[_Sync]',
            amount: Numeric | Decimal,
            currency: str,
            description: Unset[str] = UNSET,
            language: Unset[Language] = UNSET,
            callback_url: Unset[str] = UNSET,
            card_save: Unset[bool] = UNSET,
            operation: Unset[Operation] = UNSET,
        ) -> APIResponse[PayriffEnvelopeSchema[CreateOrderPayloadSchema]]:
            """Ödəniş sorğusu

            **Endpoint:** `POST /api/v3/orders`

            Example:
                ```python
                from integrify.payriff import PayriffRequest

                PayriffRequest.create_order(amount=100, currency='AZN', description='Ödəniş')
                ```

            Cavab formatı: [`PayriffEnvelopeSchema[CreateOrderPayloadSchema]`][integrify.payriff.schemas.response.PayriffEnvelopeSchema]

            Bu sorğunu göndərdikdə, cavab olaraq `payload.payment_url` gəlir. Müştəri həmin
            URL-ə daxil olub (Payriff-in hosted checkout səhifəsi — kart, Apple Pay, Google Pay
            bura daxildir, əlavə inteqrasiya lazım deyil) ödənişi tamamladıqdan sonra,
            `callback_url`-ə bir `POST` sorğusu gəlir.

            ⚠️ Bu callback **imzalanmır**. Ödənişin sübutu kimi istifadə etməyin — yalnız
            `order_id`-ni götürüb `get_order_information()` ilə əsl statusu təsdiqləyin.

            Args:
                amount: Ödəniş miqdarı. Decimal formatda.
                currency: ISO valyuta kodu (məs. `AZN`).
                description: Ödənişin təsviri. Məcburi arqument deyil.
                language: Ödəniş səhifəsinin dili. Default: `PAYRIFF_INTERFACE_LANG` (`AZ`).
                callback_url: Merchant webhook URL-i. Default: `PAYRIFF_CALLBACK_URL`.
                card_save: `True` olarsa, kart sonrakı əməliyyatlar üçün saxlanılır.
                operation: `PURCHASE` (dərhal tutur) və ya `PRE_AUTH` (bloklayır).
                    Default: `PURCHASE`. Bu kitabxana hələ `PRE_AUTH`-ın capture
                    (`/api/v3/complete`) addımını dəstəkləmir.
            """  # noqa: E501

        @overload
        def create_order(
            self: 'PayriffClientClass[_Async]',
            amount: Numeric | Decimal,
            currency: str,
            description: Unset[str] = UNSET,
            language: Unset[Language] = UNSET,
            callback_url: Unset[str] = UNSET,
            card_save: Unset[bool] = UNSET,
            operation: Unset[Operation] = UNSET,
        ) -> Coroutine[Any, Any, APIResponse[PayriffEnvelopeSchema[CreateOrderPayloadSchema]]]: ...
        def create_order(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def get_order_information(
            self: 'PayriffClientClass[_Sync]',
            order_id: str,
        ) -> APIResponse[PayriffEnvelopeSchema[OrderInformationPayloadSchema]]:
            """Sifariş haqda məlumat (statusu, tranzaksiyaları) əldə etmək üçün sorğu

            **Endpoint:** `GET /api/v3/orders/{order_id}`

            Example:
                ```python
                from integrify.payriff import PayriffRequest

                PayriffRequest.get_order_information(order_id='13aecf94-c9cd-4965-97e5-87dffe35308d')
                ```

            Cavab formatı: [`PayriffEnvelopeSchema[OrderInformationPayloadSchema]`][integrify.payriff.schemas.response.PayriffEnvelopeSchema]

            `create_order()`-dan qayıdan `order_id` ilə çağırılır. Callback-dən asılı olmadan
            əsl ödəniş statusunu təsdiqləməyin yeganə etibarlı yoludur.

            Args:
                order_id: `create_order()` cavabındakı `payload.order_id`.
            """  # noqa: E501

        @overload
        def get_order_information(
            self: 'PayriffClientClass[_Async]',
            order_id: str,
        ) -> Coroutine[
            Any, Any, APIResponse[PayriffEnvelopeSchema[OrderInformationPayloadSchema]]
        ]: ...
        def get_order_information(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def refund(
            self: 'PayriffClientClass[_Sync]',
            amount: Numeric | Decimal,
            order_id: str,
            refund_reason: Unset[str] = UNSET,
        ) -> APIResponse[PayriffEnvelopeSchema[RefundPayloadSchema]]:
            """Keçmiş ödənişi tam və ya yarımçıq geri qaytarma (refund/reverse) sorğusu

            **Endpoint:** `POST /api/v3/refund`

            Example:
                ```python
                from integrify.payriff import PayriffRequest

                # Full refund
                PayriffRequest.refund(amount=100, order_id='13aecf94-c9cd-4965-97e5-87dffe35308d')

                # Partial refund
                PayriffRequest.refund(amount=50, order_id='13aecf94-c9cd-4965-97e5-87dffe35308d')
                ```

            Cavab formatı: [`PayriffEnvelopeSchema[RefundPayloadSchema]`][integrify.payriff.schemas.response.PayriffEnvelopeSchema]

            Orijinal ödəniş `PAID` statusunda olmalıdır. Geri qaytarılan məbləğ orijinal
            məbləği keçə bilməz. Heç bir callback göndərilmir.

            Args:
                amount: Geri qaytarılacaq miqdar (tam və ya qismən).
                order_id: `create_order()` cavabındakı `payload.order_id`.
                refund_reason: Səbəb (log/reporting-də görünür). Məcburi arqument deyil.
            """  # noqa: E501

        @overload
        def refund(
            self: 'PayriffClientClass[_Async]',
            amount: Numeric | Decimal,
            order_id: str,
            refund_reason: Unset[str] = UNSET,
        ) -> Coroutine[Any, Any, APIResponse[PayriffEnvelopeSchema[RefundPayloadSchema]]]: ...
        def refund(self, *args: Any, **kwds: Any) -> Any: ...


PayriffRequest: 'PayriffClientClass[_Sync]' = PayriffClientClass(sync=True)
PayriffAsyncRequest: 'PayriffClientClass[_Async]' = PayriffClientClass(sync=False)
