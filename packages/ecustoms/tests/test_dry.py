"""`dry=True` rejimində sorğunun url, metod, header və body-sinin yoxlanılması."""

import pytest
from integrify.ecustoms import env
from integrify.ecustoms.client import ECustomsClientClass
from integrify.ecustoms.schemas.enums import CarriersDataType, PackageType, RequestSource

MAIN_PACKAGE = {
    'direction': '1',
    'tracking_no': 'TRACK-00001',
    'transport_costs': '5',
    'weight_goods': '1.5',
    'invoice_price': '20',
    'currency_type': '840',
    'document_type': 'PinCode',
    'fin': '1ABCDEF',
    'import_name': 'Ad Soyad',
    'import_address': 'Bakı, Azərbaycan',
    'phone': '994501234567',
    'export_name': 'amazon.com',
    'export_address': 'USA',
    'goods_traffic_from': '840',
    'goods_traffic_to': '031',
    'shop_type': '1',
    'goods_list': [{'name_of_goods': 'Kitab', 'goods_id': '1'}],
}


def test_api_key_and_lang_headers(ecustoms_dry_client: ECustomsClientClass):
    resp = ecustoms_dry_client.ping()

    assert resp['verb'] == 'GET'
    assert resp['url'].endswith('/api/v4/carriers/Ping')
    assert resp['headers']['lang'] == env.ECUSTOMS_LANG


def test_lang_is_configurable():
    client = ECustomsClientClass(dry=True, lang='en')
    assert client.ping()['headers']['lang'] == 'en'


def test_declare_body_is_a_json_array(ecustoms_dry_client: ECustomsClientClass):
    resp = ecustoms_dry_client.declare(packages=[MAIN_PACKAGE])

    assert resp['verb'] == 'POST'
    assert resp['url'].endswith('/api/v4/carriers')
    assert isinstance(resp['data'], list)
    assert len(resp['data']) == 1

    package = resp['data'][0]

    # DGK-nın field adları olduğu kimi göndərilməlidir
    assert package['trackinG_NO'] == 'TRACK-00001'
    assert package['idxaL_NAME'] == 'Ad Soyad'
    assert package['ixraC_ADRESS'] == 'USA'
    assert package['documenT_TYPE'] == 'PinCode'
    assert package['goodsList'] == [{'namE_OF_GOODS': 'Kitab', 'goodS_ID': '1'}]

    # verilməyən opsional field-lər payload-a düşmür
    assert 'quantitY_OF_GOODS' not in package


def test_update_declared_only_sends_given_fields(ecustoms_dry_client: ECustomsClientClass):
    resp = ecustoms_dry_client.update_declared(
        packages=[{'tracking_no': 'TRACK-00001', 'phone': '994501234567'}]
    )

    assert resp['verb'] == 'PUT'
    assert resp['data'] == [{'trackinG_NO': 'TRACK-00001', 'phone': '994501234567'}]


def test_remove_declared_url_param(ecustoms_dry_client: ECustomsClientClass):
    resp = ecustoms_dry_client.remove_declared(tracking_id='TRACK-00001')

    assert resp['verb'] == 'DELETE'
    assert resp['url'].endswith('/api/v4/carriers/TRACK-00001')
    assert resp['data'] == {}


def test_get_company_declared_url_and_body(ecustoms_dry_client: ECustomsClientClass):
    resp = ecustoms_dry_client.get_company_declared(
        offset=0,
        limit=100,
        date_from='2026-08-01',
        date_to='2026-08-17',
        package_type=PackageType.COMMERCIAL_POSTS,
    )

    assert resp['url'].endswith('/api/v4/carriers/carriersposts/0/100')
    assert resp['data'] == {
        'dateFrom': '2026-08-01',
        'dateTo': '2026-08-17',
        'packagE_TYPE': 'CommercialPosts',
    }


def test_get_airwaybill_packages(ecustoms_dry_client: ECustomsClientClass):
    resp = ecustoms_dry_client.get_airwaybill_packages(air_waybill='123-45678901')

    assert resp['url'].endswith('/api/v4/carriers/airwaybillpackages')
    assert resp['data'] == {'airWaybill': '123-45678901'}


def test_get_customs_operations(ecustoms_dry_client: ECustomsClientClass):
    resp = ecustoms_dry_client.get_customs_operations(airwaybill='123-45678901')

    assert resp['verb'] == 'GET'
    assert resp['url'].endswith('/api/v4/carriers/airwaybilloperations/123-45678901')
    assert resp['data'] == {}


def test_get_user_declared_url_and_body(ecustoms_dry_client: ECustomsClientClass):
    resp = ecustoms_dry_client.get_user_declared(offset=10, limit=20, status='0')

    assert resp['url'].endswith('/api/v4/carriers/declarations/10/20')
    assert resp['data'] == {'status': '0'}


def test_get_user_deleted_url(ecustoms_dry_client: ECustomsClientClass):
    resp = ecustoms_dry_client.get_user_deleted(offset=0, limit=5)

    assert resp['url'].endswith('/api/v4/carriers/deleteddeclarations/0/5')
    assert resp['data'] == {}


def test_approve_search_sends_data_type_as_header(ecustoms_dry_client: ECustomsClientClass):
    resp = ecustoms_dry_client.approve_search(
        declarations=[{'reg_number': '6200919000004'}],
        data_type=CarriersDataType.DELETED_DECLARATIONS,
    )

    assert resp['headers']['dataType'] == 'DeletedDeclarations'
    assert resp['data'] == [{'regNumber': '6200919000004'}]


def test_add_to_box(ecustoms_dry_client: ECustomsClientClass):
    resp = ecustoms_dry_client.add_to_box(
        parcels=[{'reg_number': '6200919000004', 'tracking_number': 'TRACK-00001'}]
    )

    assert resp['url'].endswith('/api/v4/carriers/addtoboxes')
    assert resp['data'] == [{'regNumber': '6200919000004', 'trackingNumber': 'TRACK-00001'}]


@pytest.mark.parametrize(
    ('method', 'url'),
    [
        ('cancel_add_to_box', '/api/v4/carriers/canceladdtoboxes'),
        ('cancel_depesh', '/api/v4/carriers/canceldepesh'),
    ],
)
def test_cancel_requests(ecustoms_dry_client: ECustomsClientClass, method: str, url: str):
    resp = getattr(ecustoms_dry_client, method)(parcels=[{'tracking_number': 'TRACK-00001'}])

    assert resp['url'].endswith(url)
    assert resp['data'] == [{'trackingNumber': 'TRACK-00001'}]


def test_depesh(ecustoms_dry_client: ECustomsClientClass):
    resp = ecustoms_dry_client.depesh(
        parcels=[
            {
                'reg_number': '6200919000004',
                'tracking_number': 'TRACK-00001',
                'air_waybill': '123-45678901',
                'depesh_number': 'DEP-001',
                'customs_code': '12345',
            }
        ]
    )

    assert resp['data'] == [
        {
            'regNumber': '6200919000004',
            'trackingNumber': 'TRACK-00001',
            'airWaybill': '123-45678901',
            'depeshNumber': 'DEP-001',
            'customsCode': '12345',
        }
    ]


def test_goods_group_list(ecustoms_dry_client: ECustomsClientClass):
    resp = ecustoms_dry_client.goods_group_list()

    assert resp['verb'] == 'GET'
    assert resp['url'].endswith('/api/v4/carriers/goodsgroupslist')


def test_declare_as_user_headers(ecustoms_dry_client: ECustomsClientClass):
    resp = ecustoms_dry_client.declare_as_user(
        receiver={'name': 'Ad', 'doc_no': '1ABCDEF'},
        sender={
            'direction': 1,
            'carrier_company': 'Şirkət',
            'name': 'amazon.com',
            'tracking_id': 'TRACK-00001',
        },
        request_source=RequestSource.CARRIER,
        customs_code='12345',
    )

    assert resp['url'].endswith('/api/v4/addDeclaration')
    assert resp['headers']['requestSource'] == 'Carrier'
    assert resp['headers']['customsCode'] == '12345'
    assert resp['data']['receiver'] == {'name': 'Ad', 'docNo': '1ABCDEF'}
    assert resp['data']['sender']['trackingId'] == 'TRACK-00001'


def test_undeclare_as_user_url(ecustoms_dry_client: ECustomsClientClass):
    resp = ecustoms_dry_client.undeclare_as_user(
        declaration_no='6200919000004',
        doc_no='1ABCDEF',
    )

    assert resp['url'].endswith('/api/v4/deleteDeclaration/6200919000004/1ABCDEF')
