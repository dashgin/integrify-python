from httpx import Response
from integrify.ecustoms.client import ECustomsClientClass
from pytest_mock import MockFixture

from tests.test_dry import MAIN_PACKAGE


def test_mock_declare_success(
    ecustoms_client: ECustomsClientClass,
    ecustoms_mock_success_response: Response,
    mocker: MockFixture,
):
    mocker.patch('httpx.Client.request', return_value=ecustoms_mock_success_response)

    resp = ecustoms_client.declare(packages=[MAIN_PACKAGE])

    assert resp.ok
    assert resp.body.code == 200
    assert resp.body.exception is None


def test_mock_declare_business_error(
    ecustoms_client: ECustomsClientClass,
    ecustoms_mock_error_response: Response,
    mocker: MockFixture,
):
    mocker.patch('httpx.Client.request', return_value=ecustoms_mock_error_response)

    resp = ecustoms_client.declare(packages=[MAIN_PACKAGE])

    # HTTP 200 gəlsə də, `code` 200 deyilsə, `ok` False olur
    assert resp.status_code == 200
    assert not resp.ok
    assert resp.body.code == 1001
    assert resp.body.exception.status == 'error'
    assert resp.body.exception.error_message == 'Track ID artıq mövcuddur'
    assert resp.body.exception.error_params == ['TRACK-00001']


def test_mock_get_company_declared(
    ecustoms_client: ECustomsClientClass,
    ecustoms_mock_company_declared_response: Response,
    mocker: MockFixture,
):
    mocker.patch('httpx.Client.request', return_value=ecustoms_mock_company_declared_response)

    resp = ecustoms_client.get_company_declared(offset=0, limit=100)

    assert resp.ok
    assert len(resp.body) == 1

    package = resp.body[0]
    assert package.tracking_no == 'TRACK-00001'
    assert package.import_name == 'Ad Soyad'
    assert package.status == '0'
    assert package.package_type == 'Posts'
    assert package.goods_list[0].name_of_goods == 'Kitab'


def test_mock_get_user_declared(
    ecustoms_client: ECustomsClientClass,
    ecustoms_mock_user_declared_response: Response,
    mocker: MockFixture,
):
    mocker.patch('httpx.Client.request', return_value=ecustoms_mock_user_declared_response)

    resp = ecustoms_client.get_user_declared(offset=0, limit=100)

    declaration = resp.body[0]
    assert declaration.reg_number == '6200919000004'
    assert declaration.tracking_number == 'TRACK-00001'
    assert declaration.receive_status == '0'
    assert declaration.is_updated is False
    assert declaration.goods_list[0].invoice_price == 20.0


def test_mock_get_customs_operations(
    ecustoms_client: ECustomsClientClass,
    ecustoms_mock_customs_operations_response: Response,
    mocker: MockFixture,
):
    mocker.patch('httpx.Client.request', return_value=ecustoms_mock_customs_operations_response)

    resp = ecustoms_client.get_customs_operations(airwaybill='123-45678901')

    assert resp.body.status == 30
    assert resp.body.operations[0].operation_type == 30
    assert resp.body.operations[0].operation_type_description == 'Gömrük anbarına daxil oldu'


def test_mock_goods_group_list(
    ecustoms_client: ECustomsClientClass,
    ecustoms_mock_goods_group_list_response: Response,
    mocker: MockFixture,
):
    mocker.patch('httpx.Client.request', return_value=ecustoms_mock_goods_group_list_response)

    resp = ecustoms_client.goods_group_list()

    assert resp.body[0].goods_name_az == 'Kitablar'
    assert resp.body[0].is_deleted is False


def test_mock_non_json_response(
    ecustoms_client: ECustomsClientClass,
    mocker: MockFixture,
):
    """Gateway xətası zamanı HTML qayıdarsa, sorğu axını crash olmamalıdır."""
    mocker.patch(
        'httpx.Client.request',
        return_value=Response(status_code=502, text='<html>Bad Gateway</html>'),
    )

    resp = ecustoms_client.declare(packages=[MAIN_PACKAGE])

    assert not resp.ok
    assert resp.status_code == 502
    assert resp.body.code is None
