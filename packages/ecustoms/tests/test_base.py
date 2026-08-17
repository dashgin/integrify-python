import os

import pytest
from integrify.ecustoms import env
from integrify.ecustoms.client import ECustomsClientClass
from integrify.ecustoms.schemas.enums import Direction, ResponseCode
from integrify.ecustoms.schemas.request import (
    CarriersMainData,
    DeclareRequestSchema,
    GetCompanyDeclaredRequestSchema,
    Sender,
)
from integrify.ecustoms.schemas.response import BaseResponseSchema, ExceptionSchema
from integrify.test import live
from pydantic import ValidationError

from tests.conftest import requires_env
from tests.test_dry import MAIN_PACKAGE


def test_base_url_follows_environment():
    expected = env.API.PROD_BASE_URL if env.ECUSTOMS_ENV == 'prod' else env.API.TEST_BASE_URL
    assert env.API.BASE_URL == expected


def test_client_registers_every_endpoint():
    client = ECustomsClientClass()

    assert set(client.urls) == {
        'ping',
        'declare',
        'update_declared',
        'declare_commercial',
        'declare_azerpost',
        'remove_declared',
        'get_company_declared',
        'get_airwaybill_packages',
        'get_customs_operations',
        'get_user_declared',
        'get_user_deleted',
        'approve_search',
        'add_to_box',
        'cancel_add_to_box',
        'depesh',
        'cancel_depesh',
        'goods_group_list',
        'declare_as_user',
        'undeclare_as_user',
    }


def test_every_route_declares_its_own_models():
    """Hər handler `req_model` və `resp_model`-i açıq (miras almadan) təyin etməlidir."""
    client = ECustomsClientClass()

    for route, handler in client.handlers.items():
        handler_class = type(handler)

        # `ping` üçün `dict` baza dəyəri ilə üst-üstə düşür, ona görə dəyəri yox,
        # class-ın özündə təyin olunub-olunmadığını yoxlayırıq.
        assert 'req_model' in handler_class.__dict__, route
        assert 'resp_model' in handler_class.__dict__, route
        assert handler.resp_model is not None, route


def test_unknown_request_raises_attribute_error():
    client = ECustomsClientClass()

    with pytest.raises(AttributeError):
        client.non_existent_request  # noqa: B018  # pylint: disable=pointless-statement


def test_schema_accepts_both_python_name_and_alias():
    from_python = CarriersMainData.model_validate(MAIN_PACKAGE)
    from_alias = CarriersMainData.model_validate(
        from_python.model_dump(by_alias=True, exclude_none=True)
    )

    assert from_python == from_alias


def test_direction_accepts_enum_and_raw_value():
    from_enum = CarriersMainData.model_validate({**MAIN_PACKAGE, 'direction': Direction.EXPORT})
    from_raw = CarriersMainData.model_validate({**MAIN_PACKAGE, 'direction': '2'})

    assert from_enum.direction is Direction.EXPORT
    assert from_enum == from_raw
    assert from_enum.model_dump(mode='json')['direction'] == '2'


def test_invalid_direction_is_rejected():
    with pytest.raises(ValidationError):
        CarriersMainData.model_validate({**MAIN_PACKAGE, 'direction': '9'})


def test_sender_direction_is_serialized_as_integer():
    """DGK `Sender` schema-sında `direction`-u rəqəm kimi gözləyir."""
    sender = Sender.model_validate(
        {
            'direction': Direction.IMPORT,
            'carrier_company': 'Şirkət',
            'name': 'amazon.com',
            'tracking_id': 'TRACK-00001',
        }
    )

    assert sender.model_dump(by_alias=True, mode='json')['direction'] == 1


def test_tracking_no_pattern_is_validated():
    with pytest.raises(ValidationError):
        CarriersMainData.model_validate({**MAIN_PACKAGE, 'tracking_no': 'a b'})


@pytest.mark.parametrize('raw', [9, '9', '009', ResponseCode.ERROR_OCCURRED])
def test_response_code_parses_every_form(raw):
    assert ResponseCode.parse(raw) is ResponseCode.ERROR_OCCURRED


@pytest.mark.parametrize('raw', [None, '', 'abc', 999])
def test_unknown_response_code_is_none(raw):
    """DGK yeni kod əlavə etdikdə kod sınmamalıdır."""
    assert ResponseCode.parse(raw) is None


def test_response_code_numeric():
    assert ResponseCode.SUCCESS.numeric == 200
    assert ResponseCode.ERROR_OCCURRED.numeric == 9


def test_schemas_expose_parsed_error_code():
    body = BaseResponseSchema.model_validate({'code': 15})
    exception = ExceptionSchema.model_validate({'code': '015'})

    assert body.error_code is ResponseCode.GOODS_ALREADY_ADDED
    assert exception.error_code is ResponseCode.GOODS_ALREADY_ADDED


def test_limit_is_capped_at_100():
    with pytest.raises(ValidationError):
        GetCompanyDeclaredRequestSchema.model_validate({'offset': 0, 'limit': 101})


def test_max_200_packages_per_request():
    with pytest.raises(ValidationError):
        DeclareRequestSchema.model_validate({'packages': [MAIN_PACKAGE] * 201})


def test_max_40_goods_per_package():
    with pytest.raises(ValidationError):
        CarriersMainData.model_validate(
            {**MAIN_PACKAGE, 'goods_list': [{'name_of_goods': 'Kitab'}] * 41}
        )


@requires_env()
@live
def test_ping(ecustoms_client: ECustomsClientClass):
    assert ecustoms_client.ping().status_code == 200


@requires_env()
@live
def test_goods_group_list(ecustoms_client: ECustomsClientClass):
    resp = ecustoms_client.goods_group_list()

    assert resp.ok
    assert resp.body


@requires_env('ECUSTOMS_TRACKING_ID')
@live
def test_get_company_declared_by_tracking_number(ecustoms_client: ECustomsClientClass):
    tracking_number = os.getenv('ECUSTOMS_TRACKING_ID')
    resp = ecustoms_client.get_company_declared(
        offset=0,
        limit=1,
        tracking_number=tracking_number,
    )

    assert resp.ok
    assert resp.body[0].tracking_no == tracking_number
