from typing import TYPE_CHECKING

from httpx import Response
from pytest_mock import MockerFixture

from tests.mocks import ACCOUNT_IN_REVIEW_CODE

if TYPE_CHECKING:
    from integrify.payriff.client import PayriffClientClass


def test_create_order_request(
    payriff_client: 'PayriffClientClass',
    payriff_mock_create_order_response: Response,
    mocker: MockerFixture,
):
    with mocker.patch('httpx.Client.request', return_value=payriff_mock_create_order_response):
        resp = payriff_client.create_order(amount=1, currency='AZN', description='test')

        assert resp.ok
        assert resp.body.code == '00000'
        assert resp.body.payload is not None
        assert resp.body.payload.order_id == '13aecf94-c9cd-4965-97e5-87dffe35308d'
        assert resp.body.payload.payment_url.startswith('https://sbpay.payriff.com/')


def test_create_order_account_in_review(
    payriff_client: 'PayriffClientClass',
    payriff_mock_create_order_account_in_review_response: Response,
    mocker: MockerFixture,
):
    """Real, live-captured shape of the 'account not approved yet' error — see
    `tests/mocks.py`. A merchant stuck here gets no successful response from any
    endpoint, so this is the response every consumer needs to handle gracefully."""
    with mocker.patch(
        'httpx.Client.request',
        return_value=payriff_mock_create_order_account_in_review_response,
    ):
        resp = payriff_client.create_order(amount=1, currency='AZN')

        assert not resp.ok
        assert resp.status_code == 400
        assert resp.body.code == ACCOUNT_IN_REVIEW_CODE
        assert resp.body.payload is None


def test_get_order_information_request(
    payriff_client: 'PayriffClientClass',
    payriff_mock_order_information_response: Response,
    mocker: MockerFixture,
):
    with mocker.patch(
        'httpx.Client.request',
        return_value=payriff_mock_order_information_response,
    ):
        resp = payriff_client.get_order_information(order_id='f3a9b8b4-2c1d-4c5e-9c61-7a2b4e91d210')

        assert resp.ok
        assert resp.body.payload is not None
        assert resp.body.payload.payment_status == 'PAID'
        assert resp.body.payload.currency_type == 'AZN'
        assert len(resp.body.payload.transactions) == 1
        assert resp.body.payload.transactions[0].card_details.brand == 'VISA'


def test_refund_request(
    payriff_client: 'PayriffClientClass',
    payriff_mock_refund_response: Response,
    mocker: MockerFixture,
):
    with mocker.patch('httpx.Client.request', return_value=payriff_mock_refund_response):
        resp = payriff_client.refund(
            amount=50,
            order_id='991ef25f-c8cb-4eff-aa30-9d1d534ecd31',
            refund_reason='Refund',
        )

        assert resp.ok
        assert resp.body.code == '00000'
