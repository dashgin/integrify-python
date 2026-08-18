from decimal import Decimal

from integrify.payriff.schemas.callback import CallbackDataSchema
from integrify.payriff.schemas.request import CreateOrderRequestSchema
from integrify.payriff.schemas.response import CreateOrderPayloadSchema, PayriffEnvelopeSchema


def test_create_order_request_serializes_camel_case():
    req = CreateOrderRequestSchema(
        amount=Decimal('1.00'),
        currency='AZN',
        callback_url='https://merchant.az/api/v1/payment/callback',
        card_save=True,
    )

    dumped = req.model_dump(by_alias=True, mode='json')

    assert dumped['callbackUrl'] == 'https://merchant.az/api/v1/payment/callback'
    assert dumped['cardSave'] is True
    assert 'callback_url' not in dumped
    assert 'card_save' not in dumped


def test_envelope_parses_camel_case_payload():
    envelope = PayriffEnvelopeSchema[CreateOrderPayloadSchema].model_validate(
        {
            'code': '00000',
            'message': 'Operation performed successfully',
            'responseId': 'abc123',
            'payload': {
                'orderId': 'order-1',
                'paymentUrl': 'https://pay.payriff.com/r/order-1',
                'transactionId': 1,
            },
        }
    )

    assert envelope.response_id == 'abc123'
    assert envelope.payload.order_id == 'order-1'
    assert envelope.payload.payment_url == 'https://pay.payriff.com/r/order-1'


def test_callback_schema_accepts_order_information_shape():
    """The webhook body schema is a best-effort guess (see the docstring on
    `CallbackDataSchema`) modeled on the `get_order_information` payload shape —
    verify it at least parses that shape without raising."""
    callback = CallbackDataSchema.model_validate(
        {
            'orderId': 'order-1',
            'amount': '10.00',
            'currencyType': 'AZN',
            'operationType': 'PURCHASE',
            'paymentStatus': 'PAID',
        }
    )

    assert callback.order_id == 'order-1'
    assert callback.payment_status == 'PAID'
