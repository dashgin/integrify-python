import pytest
from httpx import Response


@pytest.fixture(scope='package')
def ecustoms_mock_success_response():
    return Response(
        status_code=200,
        json={'code': 200, 'data': None, 'exception': None},
    )


@pytest.fixture(scope='package')
def ecustoms_mock_error_response():
    return Response(
        status_code=200,
        json={
            'code': 1001,
            'data': None,
            'exception': {
                'status': 'error',
                'code': '1001',
                'errorMessage': 'Track ID artıq mövcuddur',
                'validationError': None,
                'errorParams': ['TRACK-00001'],
            },
        },
    )


@pytest.fixture(scope='package')
def ecustoms_mock_company_declared_response():
    return Response(
        status_code=200,
        json=[
            {
                'id': '1',
                'direction': '1',
                'trackinG_NO': 'TRACK-00001',
                'transP_COSTS': '5',
                'weighT_GOODS': '1.5',
                'invoyS_PRICE': '20',
                'currencY_TYPE': '840',
                'documenT_TYPE': 'PinCode',
                'fin': '1ABCDEF',
                'idxaL_NAME': 'Ad Soyad',
                'idxaL_ADRESS': 'Bakı, Azərbaycan',
                'phone': '994501234567',
                'ixraC_NAME': 'amazon.com',
                'ixraC_ADRESS': 'USA',
                'goodS_TRAFFIC_FR': '840',
                'goodS_TRAFFIC_TO': '031',
                'status': '0',
                'packagE_TYPE': 'Posts',
                'goodsList': [{'goodS_ID': '1', 'namE_OF_GOODS': 'Kitab'}],
            }
        ],
    )


@pytest.fixture(scope='package')
def ecustoms_mock_user_declared_response():
    return Response(
        status_code=200,
        json=[
            {
                'id': '1',
                'regNumber': '6200919000004',
                'trackingNumber': 'TRACK-00001',
                'payStatus_Id': '2',
                'payStatus': 'Ödəniş tələb olunmur',
                'receiveStatus': '0',
                'approveStatus': '0',
                'pinNumber': '1ABCDEF',
                'importName': 'Ad Soyad',
                'insertDate': '2026-08-17T10:00:00',
                'isUpdated': False,
                'goodsList': [
                    {
                        'goodsName': 'Kitab',
                        'quantity': 1.0,
                        'currencyType': '840',
                        'invoicePrice': 20.0,
                    }
                ],
            }
        ],
    )


@pytest.fixture(scope='package')
def ecustoms_mock_customs_operations_response():
    return Response(
        status_code=200,
        json={
            'Status': 30,
            'Operations': [
                {
                    'OperationType': 30,
                    'OperationTypeDescription': 'Gömrük anbarına daxil oldu',
                    'OperationDate': '2026-08-17T10:00:00',
                }
            ],
        },
    )


@pytest.fixture(scope='package')
def ecustoms_mock_goods_group_list_response():
    return Response(
        status_code=200,
        json=[
            {
                'id': '1',
                'parentId': None,
                'goodsNameAz': 'Kitablar',
                'goodsNameEn': 'Books',
                'goodsNameRu': 'Книги',
                'isDeleted': False,
            }
        ],
    )
