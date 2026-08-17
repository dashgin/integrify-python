from functools import cached_property
from typing import Any, ClassVar

import httpx
from integrify.api import APIPayloadHandler
from integrify.ecustoms import env
from integrify.ecustoms.schemas.enums import ResponseCode
from integrify.ecustoms.schemas.request import (
    AddToBoxRequestSchema,
    AirwaybillPackagesRequestSchema,
    ApproveSearchRequestSchema,
    CustomsOperationsRequestSchema,
    DeclareAsUserRequestSchema,
    DeclareAzerpostRequestSchema,
    DeclareCommercialRequestSchema,
    DeclareRequestSchema,
    DepeshRequestSchema,
    GetCompanyDeclaredRequestSchema,
    GetUserDeclarationsRequestSchema,
    GoodsGroupListRequestSchema,
    ParcelListRequestSchema,
    PingRequestSchema,
    RemoveDeclaredRequestSchema,
    UndeclareAsUserRequestSchema,
    UpdateDeclaredRequestSchema,
)
from integrify.ecustoms.schemas.response import (
    AirwaybillOperationsSchema,
    BaseResponseSchema,
    CarriersDepeshInfoSchema,
    CarriersFullDataSchema,
    DeclarationInfoSchema,
    DeletedDeclarationSchema,
    GoodsGroupSchema,
)
from integrify.schemas import APIResponse, PayloadBaseModel


class ECustomsPayloadHandler(APIPayloadHandler):
    """E-Customs üçün baza handler.

    * Bütün sorğulara `ApiKey` header-i əlavə edir.
    * `None` olan field-ləri payload-dan çıxarır (DGK API-də opsional field-lərin
      çoxu `null` gözləmir).
    * `header_fields` vasitəsilə hansı funksiya parametrlərinin body-yə yox,
      header-ə getdiyini bildirir (bax:
      [`ECustomsClientClass._build_request_lambda`][integrify.ecustoms.client.ECustomsClientClass]).
    """

    header_fields: ClassVar[dict[str, str]] = {}
    """Funksiya parametrinin adı -> HTTP header-in adı"""

    @cached_property
    def headers(self) -> dict:
        headers = {'Content-Type': 'application/json'}

        if env.ECUSTOMS_API_KEY:
            headers['ApiKey'] = env.ECUSTOMS_API_KEY

        return headers

    def handle_payload(self, req_model: PayloadBaseModel | None, *args, **kwds):
        if self.req_model and req_model is not None:
            return req_model.model_dump(
                by_alias=True,
                exclude=self.req_model.URL_PARAM_FIELDS,
                exclude_none=True,
                mode='json',
            )

        assert not args

        return kwds


class BaseResponsePayloadHandler(ECustomsPayloadHandler):
    """`BaseResponse` qaytaran sorğular üçün handler.

    HTTP status kodu 200 olsa belə, DGK cavabın `code` field-ində əməliyyatın
    nəticəsini bildirir; ona görə `APIResponse.ok` həmin field-ə əsasən təyin olunur.
    """

    resp_model = BaseResponseSchema

    def handle_response(self, resp: httpx.Response) -> Any:
        api_resp: APIResponse[BaseResponseSchema] = super().handle_response(resp)

        if api_resp.body.code is not None:
            api_resp.ok = api_resp.body.code == ResponseCode.SUCCESS.numeric

        return api_resp


class ListBodyPayloadHandler(BaseResponsePayloadHandler):
    """Body-si JSON array olan sorğular üçün handler.

    Baza `handle_request` funksiyası payload-u dict kimi qurur; bu endpoint-lər isə
    kök səviyyəsində array gözləyir, ona görə payload-dan yalnız `body_field`
    listini götürürük.
    """

    body_field: ClassVar[str] = ''

    def handle_request(self, req_model: PayloadBaseModel | None, *args, **kwds):
        payload = self.handle_payload(req_model, *args, **kwds)
        return payload.get(self.body_field, [])


###################################################################################################


class PingPayloadHandler(ECustomsPayloadHandler):
    req_model = PingRequestSchema
    resp_model = dict


class DeclarePayloadHandler(ListBodyPayloadHandler):
    req_model = DeclareRequestSchema
    resp_model = BaseResponseSchema
    body_field = 'packages'


class UpdateDeclaredPayloadHandler(ListBodyPayloadHandler):
    req_model = UpdateDeclaredRequestSchema
    resp_model = BaseResponseSchema
    body_field = 'packages'


class DeclareCommercialPayloadHandler(ListBodyPayloadHandler):
    req_model = DeclareCommercialRequestSchema
    resp_model = BaseResponseSchema
    body_field = 'packages'


class DeclareAzerpostPayloadHandler(ListBodyPayloadHandler):
    req_model = DeclareAzerpostRequestSchema
    resp_model = BaseResponseSchema
    body_field = 'packages'


class RemoveDeclaredPayloadHandler(BaseResponsePayloadHandler):
    req_model = RemoveDeclaredRequestSchema
    resp_model = BaseResponseSchema


class GetCompanyDeclaredPayloadHandler(ECustomsPayloadHandler):
    req_model = GetCompanyDeclaredRequestSchema
    resp_model = list[CarriersFullDataSchema]


class AirwaybillPackagesPayloadHandler(ECustomsPayloadHandler):
    req_model = AirwaybillPackagesRequestSchema
    resp_model = list[CarriersDepeshInfoSchema]


class CustomsOperationsPayloadHandler(ECustomsPayloadHandler):
    req_model = CustomsOperationsRequestSchema
    resp_model = AirwaybillOperationsSchema


class GetUserDeclaredPayloadHandler(ECustomsPayloadHandler):
    req_model = GetUserDeclarationsRequestSchema
    resp_model = list[DeclarationInfoSchema]


class GetUserDeletedPayloadHandler(ECustomsPayloadHandler):
    req_model = GetUserDeclarationsRequestSchema
    resp_model = list[DeletedDeclarationSchema]


class ApproveSearchPayloadHandler(ListBodyPayloadHandler):
    req_model = ApproveSearchRequestSchema
    resp_model = BaseResponseSchema
    body_field = 'declarations'
    header_fields = {'data_type': 'dataType'}


class AddToBoxPayloadHandler(ListBodyPayloadHandler):
    req_model = AddToBoxRequestSchema
    resp_model = BaseResponseSchema
    body_field = 'parcels'


class ParcelListPayloadHandler(ListBodyPayloadHandler):
    req_model = ParcelListRequestSchema
    resp_model = BaseResponseSchema
    body_field = 'parcels'


class DepeshPayloadHandler(ListBodyPayloadHandler):
    req_model = DepeshRequestSchema
    resp_model = BaseResponseSchema
    body_field = 'parcels'


class GoodsGroupListPayloadHandler(ECustomsPayloadHandler):
    req_model = GoodsGroupListRequestSchema
    resp_model = list[GoodsGroupSchema]


class DeclareAsUserPayloadHandler(BaseResponsePayloadHandler):
    req_model = DeclareAsUserRequestSchema
    resp_model = BaseResponseSchema
    header_fields = {'request_source': 'requestSource', 'customs_code': 'customsCode'}


class UndeclareAsUserPayloadHandler(BaseResponsePayloadHandler):
    req_model = UndeclareAsUserRequestSchema
    resp_model = BaseResponseSchema
    header_fields = {'request_source': 'requestSource', 'customs_code': 'customsCode'}
