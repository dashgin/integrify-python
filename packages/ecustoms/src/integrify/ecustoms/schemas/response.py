from typing import Any

from integrify.ecustoms.schemas.enums import ResponseCode
from integrify.ecustoms.schemas.utils import BaseSchema
from pydantic import Field


class ExceptionSchema(BaseSchema):
    """Xəta məlumatları"""

    status: str | None = None
    """Xəta növü: `error`, `warn`, `info` (bax: `ExceptionStatus`)"""

    code: str | None = None
    """Xəta kodu"""

    error_message: Any = Field(default=None, alias='errorMessage')
    """Xəta mesajı"""

    validation_error: Any = Field(default=None, alias='validationError')
    """Validasiya mesajı"""

    error_params: list[str] | None = Field(default=None, alias='errorParams')
    """Xəta parametrləri"""

    @property
    def error_code(self) -> ResponseCode | None:
        """`code`-un `ResponseCode` qarşılığı; tanınmayan kod üçün `None`"""
        return ResponseCode.parse(self.code)


class BaseResponseSchema(BaseSchema):
    """Məlumat dəyişdirən sorğuların standart cavabı"""

    code: int | None = None
    """Servis uğurlu olduqda `200`, digər bütün hallarda 0-dan fərqli bir dəyər olacaq"""

    data: Any = None
    """Servis uğurlu olduqda məlumat, digər bütün hallarda `None` olacaq"""

    exception: ExceptionSchema | None = None
    """Xəta baş verdikdə xətanın detalları"""

    @property
    def error_code(self) -> ResponseCode | None:
        """`code`-un `ResponseCode` qarşılığı; tanınmayan kod üçün `None`"""
        return ResponseCode.parse(self.code)


class CarriersGoodsSchema(BaseSchema):
    """Bağlamanın içindəki mal"""

    goods_id: str | None = Field(default=None, alias='goodS_ID')
    """Malın kateqoriyası"""

    name_of_goods: str | None = Field(default=None, alias='namE_OF_GOODS')
    """Malın adı"""


class CarriersFullDataSchema(BaseSchema):
    """Daşıyıcı şirkətin əlavə etdiyi bağlamanın tam məlumatları"""

    id: str | None = None
    """Bağlamanın unikal ID kodu"""

    direction: str | None = None
    """Bağlamanın istiqaməti (bax: `Direction`)"""

    tracking_no: str | None = Field(default=None, alias='trackinG_NO')
    """Bağlamanın Track ID-si"""

    transport_costs: str | None = Field(default=None, alias='transP_COSTS')
    """Bağlamanın daşınma xərcləri"""

    weight_goods: str | None = Field(default=None, alias='weighT_GOODS')
    """Bağlamanın çəkisi"""

    quantity_of_goods: str | None = Field(default=None, alias='quantitY_OF_GOODS')
    """Bağlamanın sayı"""

    invoice_price: str | None = Field(default=None, alias='invoyS_PRICE')
    """Bağlamanın dəyəri (original)"""

    currency_type: str | None = Field(default=None, alias='currencY_TYPE')
    """Bağlamanın original dəyərinin daxil edildiyi valyuta"""

    invoice_azn: str | None = Field(default=None, alias='invoyS_AZN')
    """Bağlamanın dəyəri (AZN)"""

    invoice_usd: str | None = Field(default=None, alias='invoyS_USD')
    """Bağlamanın dəyəri (USD)"""

    document_type: str | None = Field(default=None, alias='documenT_TYPE')
    """Bağlama sahibinin sənədinin tipi (bax: `DocumentType`)"""

    fin: str | None = None
    """Bağlama sahibinin FİN kodu"""

    voen: str | None = None
    """Şirkətin VÖEN-i"""

    import_name: str | None = Field(default=None, alias='idxaL_NAME')
    """Bağlama sahibinin adı"""

    import_address: str | None = Field(default=None, alias='idxaL_ADRESS')
    """Bağlama sahibinin ünvanı"""

    phone: str | None = None
    """Bağlama sahibinin telefon nömrəsi"""

    export_name: str | None = Field(default=None, alias='ixraC_NAME')
    """Malın alış ünvanı və ya göndərən"""

    export_address: str | None = Field(default=None, alias='ixraC_ADRESS')
    """Göndərənin ünvanı"""

    goods_traffic_from: str | None = Field(default=None, alias='goodS_TRAFFIC_FR')
    """Bağlamanın çıxış ölkəsi"""

    goods_traffic_to: str | None = Field(default=None, alias='goodS_TRAFFIC_TO')
    """Bağlamanın giriş ölkəsi"""

    insert_date: str | None = Field(default=None, alias='inserT_DATE')
    """Bağlamanın əlavə edilmə tarixi"""

    airwaybill: str | None = None
    """Aviaqaimə nömrəsi"""

    depesh_number: str | None = Field(default=None, alias='depesH_NUMBER')
    """Bağlamanın depeş nömrəsi"""

    depesh_date: str | None = Field(default=None, alias='depesH_DATE')
    """Depeş sorğusunun göndərilmə tarixi"""

    status: str | None = None
    """Bağlamanın statusu (bax: `PackageStatus`)"""

    ecom_reg_number: str | None = Field(default=None, alias='ecoM_REGNUMBER')
    """Bağlamaya yazılan bəyannamənin nömrəsi"""

    package_type: str | None = Field(default=None, alias='packagE_TYPE')
    """Bağlamanın tipi (bax: `PackageType`)"""

    shop_type: str | None = Field(default=None, alias='shoP_TYPE')
    """Mağazanın tipi"""

    goods_list: list[CarriersGoodsSchema] | None = Field(default=None, alias='goodsList')
    """Bağlamadakı mallar"""


class CarriersDepeshInfoSchema(BaseSchema):
    """Aviaqaimə üzrə depeş göndərilmiş bağlamanın məlumatları"""

    tracking_no: str | None = Field(default=None, alias='trackinG_NO')
    """Bağlamanın Track ID-si"""

    weight_of_goods: float | None = Field(default=None, alias='weighT_OF_GOODS')
    """Bağlamanın çəkisi"""

    airwaybill: str | None = None
    """Aviaqaimə nömrəsi"""

    depesh_number: str | None = Field(default=None, alias='depesH_NUMBER')
    """Depeş nömrəsi"""

    depesh_date: str | None = Field(default=None, alias='depesH_DATE')
    """Depeş sorğusunun göndərilmə tarixi"""


class OperationSchema(BaseSchema):
    """Gömrükdə aparılmış əməliyyat"""

    operation_type: int | None = Field(default=None, alias='OperationType')
    """Əməliyyatın tipi"""

    operation_type_description: str | None = Field(
        default=None,
        alias='OperationTypeDescription',
    )
    """Əməliyyatın təsviri"""

    operation_date: str | None = Field(default=None, alias='OperationDate')
    """Əməliyyatın tarixi"""


class AirwaybillOperationsSchema(BaseSchema):
    """Aviaqaimə üzrə gömrük əməliyyatları"""

    status: int | None = Field(default=None, alias='Status')
    """Aviaqaimənin statusu (bax: `AirwaybillStatus`)"""

    operations: list[OperationSchema] | None = Field(default=None, alias='Operations')
    """Aparılmış əməliyyatlar. Boş qayıdarsa, heç bir əməliyyat aparılmayıb deməkdir."""


class DeclarationGoodsSchema(BaseSchema):
    """Bəyannamədəki mal"""

    main_goods_group_unic_code: str | None = Field(default=None, alias='mainGoodsGroupUnicCode')
    """Malın aid olduğu əsas kateqoriya"""

    sub_goods_unic_code: str | None = Field(default=None, alias='subGoodsUnicCode')
    """Malın aid olduğu alt kateqoriya"""

    goods_name: str | None = Field(default=None, alias='goodsName')
    """Malın adı"""

    quantity_unit: str | None = Field(default=None, alias='quantityUnit')
    """Ölçü vahidi"""

    quantity: float | None = None
    """Malın miqdarı"""

    quantity_full: str | None = Field(default=None, alias='quantityFull')
    """Malın miqdarı (mətn formatında)"""

    currency_type: str | None = Field(default=None, alias='currencyType')
    """Malın dəyərinin daxil edildiyi valyuta"""

    invoice_price: float | None = Field(default=None, alias='invoicePrice')
    """Malın dəyəri"""

    invoice_price_full: str | None = Field(default=None, alias='invoicePriceFull')
    """Malın dəyəri (mətn formatında)"""

    invoice_price_usd: str | None = Field(default=None, alias='invoicePriceUsd')
    """Malın dəyəri (USD). İlk malda daşınma xərci bu qiymətin üstünə əlavə edilir."""

    invoice_price_usd_number: float | None = Field(default=None, alias='invoicePriceUsdNumber')
    """Malın dəyəri (USD, rəqəm formatında)"""

    shipping_cost: float | None = Field(default=None, alias='shippingCost')
    """Bağlamanın daşınma xərci (USD)"""


class DeclarationInfoSchema(BaseSchema):
    """Vətəndaşın yazdığı bəyannamənin məlumatları"""

    id: str | None = None
    """Bəyannamənin unikal ID kodu"""

    reg_number: str | None = Field(default=None, alias='regNumber')
    """Bəyannamə nömrəsi"""

    tracking_number: str | None = Field(default=None, alias='trackingNumber')
    """Bağlamanın Track ID-si"""

    pay_status_id: str | None = Field(default=None, alias='payStatus_Id')
    """Bəyannamənin limit statusu (kod) (bax: `PayStatus`)"""

    pay_status: str | None = Field(default=None, alias='payStatus')
    """Bəyannamənin limit statusunun təsviri"""

    receive_status: str | None = Field(default=None, alias='receiveStatus')
    """Bəyannamənin statusu (bax: `DeclarationStatus`)"""

    approve_status: str | None = Field(default=None, alias='approveStatus')
    """Bəyannamənin response listdən çıxarılma statusu (bax: `ApproveStatus`)"""

    pin_number: str | None = Field(default=None, alias='pinNumber')
    """Bağlama sahibinin FİN kodu"""

    import_name: str | None = Field(default=None, alias='importName')
    """Bağlama sahibinin adı"""

    phone: str | None = None
    """Bağlama sahibinin telefon nömrəsi"""

    export_name: str | None = Field(default=None, alias='exportName')
    """Malın alış ünvanı və ya göndərən"""

    from_country: str | None = Field(default=None, alias='fromCountry')
    """Bağlamanın çıxış ölkəsi"""

    carrier_voen: str | None = Field(default=None, alias='carrierVoen')
    """Daşıyıcının VÖEN-i"""

    insert_date: str | None = Field(default=None, alias='insertDate')
    """Bəyannamənin yazılma tarixi"""

    is_updated: bool | None = Field(default=None, alias='isUpdated')
    """Bəyannaməyə düzəliş edilibmi"""

    goods_list: list[DeclarationGoodsSchema] | None = Field(default=None, alias='goodsList')
    """Bəyannamədəki mallar"""


class DeletedDeclarationSchema(BaseSchema):
    """Silinmiş bəyannamə"""

    reg_number: str | None = Field(default=None, alias='regNumber')
    """Bəyannamənin nömrəsi"""


class GoodsGroupSchema(BaseSchema):
    """Sistemdə istifadə olunan mal qrupu"""

    id: str | None = None
    """Kateqoriyanın ID-si"""

    parent_id: str | None = Field(default=None, alias='parentId')
    """Üst kateqoriyanın ID-si"""

    goods_name_az: str | None = Field(default=None, alias='goodsNameAz')
    """Kateqoriyanın Azərbaycan dilində adı"""

    goods_name_en: str | None = Field(default=None, alias='goodsNameEn')
    """Kateqoriyanın ingilis dilində adı"""

    goods_name_ru: str | None = Field(default=None, alias='goodsNameRu')
    """Kateqoriyanın rus dilində adı"""

    is_deleted: bool | None = Field(default=None, alias='isDeleted')
    """`True` olarsa, yeni mallar üçün bu kateqoriya göstərilməməlidir"""
