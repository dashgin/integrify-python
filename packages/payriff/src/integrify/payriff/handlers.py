from functools import cached_property

from integrify.api import APIPayloadHandler
from integrify.payriff import env
from integrify.payriff.schemas.request import (
    CreateOrderRequestSchema,
    GetOrderInformationRequestSchema,
    RefundRequestSchema,
)
from integrify.payriff.schemas.response import (
    CreateOrderPayloadSchema,
    OrderInformationPayloadSchema,
    PayriffEnvelopeSchema,
    RefundPayloadSchema,
)


class BasePayloadHandler(APIPayloadHandler):
    """Payriff üçün baza handler. `req_model`/`resp_model` alt class-larda
    ClassVar kimi təyin olunur."""

    @cached_property
    def headers(self) -> dict:
        return {
            'Authorization': env.PAYRIFF_SECRET_KEY,
            'Content-Type': 'application/json',
        }


class CreateOrderPayloadHandler(BasePayloadHandler):
    req_model = CreateOrderRequestSchema
    resp_model = PayriffEnvelopeSchema[CreateOrderPayloadSchema]


class GetOrderInformationPayloadHandler(BasePayloadHandler):
    req_model = GetOrderInformationRequestSchema
    resp_model = PayriffEnvelopeSchema[OrderInformationPayloadSchema]


class RefundPayloadHandler(BasePayloadHandler):
    req_model = RefundRequestSchema
    resp_model = PayriffEnvelopeSchema[RefundPayloadSchema]
