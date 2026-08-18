import pytest
from httpx import Response

# The "account in review" fixtures below are a REAL response, captured live against
# api.payriff.com/api/v3 with a genuine (but not-yet-approved) sandbox merchant key —
# not a guess. Every merchant starts in Development mode but must first clear an
# application review before any endpoint accepts requests.
ACCOUNT_IN_REVIEW_CODE = '01000'
ACCOUNT_IN_REVIEW_MESSAGE = 'Application already in Review, Please wait.\n Support ticket: 611044'


@pytest.fixture(scope='package')
def payriff_mock_create_order_response():
    return Response(
        status_code=200,
        json={
            'code': '00000',
            'message': 'Operation performed successfully',
            'route': 'dashboard/main',
            'internalMessage': None,
            'responseId': 'c1d4ea57b0b0d4fce846ea38ccebb7b3f',
            'payload': {
                'orderId': '13aecf94-c9cd-4965-97e5-87dffe35308d',
                'sessionId': '13aecf94-c9cd-4965-97e5-87dffe353088d',
                'paymentUrl': (
                    'https://sbpay.payriff.com/r/13aecf94-c9cd-4965-97e5-87dffe35308d?type=direct'
                ),
                'transactionId': 1152924,
            },
        },
    )


@pytest.fixture(scope='package')
def payriff_mock_create_order_account_in_review_response():
    # Real, live-captured response — see the module docstring above.
    return Response(
        status_code=400,
        json={
            'code': ACCOUNT_IN_REVIEW_CODE,
            'message': ACCOUNT_IN_REVIEW_MESSAGE,
            'route': 'dashboard/main',
            'internalMessage': None,
            'responseId': '1519cf9e42a148a79c8ce6d6cb89a2b1',
            'responseDetails': None,
        },
    )


@pytest.fixture(scope='package')
def payriff_mock_order_information_response():
    return Response(
        status_code=200,
        json={
            'code': '00000',
            'message': 'Operation performed successfully',
            'route': 'dashboard/main',
            'internalMessage': None,
            'responseId': 'b617c1a4d0f3480f9a1e2c9a4c8f3b21',
            'payload': {
                'orderId': 'f3a9b8b4-2c1d-4c5e-9c61-7a2b4e91d210',
                'amount': 149.99,
                'currencyType': 'AZN',
                'merchantName': 'Example Merchant LLC',
                'operationType': 'PURCHASE',
                'paymentStatus': 'PAID',
                'auto': False,
                'createdDate': '2025-01-15T12:34:56Z',
                'description': 'Online purchase for order #INV-2025-0001',
                'transactions': [
                    {
                        'uuid': '9b4f2e7c-5e13-4b07-9f28-5a7c4ab0f2e3',
                        'createdDate': '2025-01-15T12:35:10Z',
                        'status': 'PAID',
                        'channel': 'ACQUIRING_BANK',
                        'channelType': 'ON_US',
                        'requestRrn': '123456789012',
                        'responseRrn': '112345678913',
                        'pan': '411111******1111',
                        'paymentWay': 'DIRECT',
                        'cardDetails': {
                            'maskedPan': '411111******1111',
                            'brand': 'VISA',
                            'cardHolderName': 'JOHN DOE',
                        },
                        'merchantCategory': '5732',
                        'installment': {'type': 'NONE', 'period': None},
                    }
                ],
            },
        },
    )


@pytest.fixture(scope='package')
def payriff_mock_refund_response():
    return Response(
        status_code=200,
        json={
            'code': '00000',
            'message': 'Operation performed successfully',
            'route': 'dashboard/main',
            'internalMessage': None,
            'responseId': '03c7047b600e425eb581aa0a59d4a177',
            'payload': None,
        },
    )
