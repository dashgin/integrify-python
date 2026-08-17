from integrify.ecustoms.schemas.enums import Direction, DocumentType, PackageType
from integrify.ecustoms.schemas.utils import BaseSchema
from integrify.schemas import PayloadBaseModel
from pydantic import Field, field_serializer

# ------------------------------------------------------------------------------------------------ #
#  Sorğu daxilindəki obyektlər                                                                     #
# ------------------------------------------------------------------------------------------------ #


class CarriersGoods(BaseSchema):
    """Bağlamanın içindəki mal"""

    name_of_goods: str = Field(alias='namE_OF_GOODS', max_length=500)
    """Malın adı"""

    goods_id: str | None = Field(default=None, alias='goodS_ID')
    """Malın kateqoriyası (bax: `goods_group_list` sorğusu)"""


class CarriersMainData(BaseSchema):
    """Adi (qeyri-kommersiya) bağlamanın məlumatları"""

    direction: Direction
    """Bağlamanın istiqaməti"""

    tracking_no: str = Field(alias='trackinG_NO', max_length=50, pattern=r'^[A-Za-z0-9\-]{5,50}$')
    """Bağlamanın Track ID-si"""

    transport_costs: str = Field(alias='transP_COSTS')
    """Bağlamanın daşınma xərcləri"""

    weight_goods: str = Field(alias='weighT_GOODS')
    """Bağlamanın çəkisi"""

    invoice_price: str = Field(alias='invoyS_PRICE')
    """Bağlamanın qiyməti"""

    currency_type: str = Field(alias='currencY_TYPE', min_length=1)
    """Bağlamanın qiymətinin daxil edildiyi valyuta"""

    document_type: DocumentType = Field(alias='documenT_TYPE')
    """Bağlama sahibinin sənədinin tipi"""

    fin: str = Field(max_length=30, min_length=1)
    """Bağlama sahibinin FİN kodu (və ya xarici pasport nömrəsi)"""

    import_name: str = Field(alias='idxaL_NAME', max_length=100, min_length=1)
    """Bağlama sahibinin adı"""

    import_address: str = Field(alias='idxaL_ADRESS', max_length=200, min_length=1)
    """Bağlama sahibinin ünvanı"""

    phone: str = Field(max_length=30, min_length=5)
    """Bağlama sahibinin telefon nömrəsi"""

    export_name: str = Field(alias='ixraC_NAME', max_length=100, min_length=1)
    """Bağlamanın alış ünvanı və ya göndərən"""

    export_address: str = Field(alias='ixraC_ADRESS', max_length=200, min_length=1)
    """Göndərənin ünvanı"""

    goods_traffic_from: str = Field(alias='goodS_TRAFFIC_FR', min_length=1)
    """Bağlamanın çıxış ölkəsi"""

    goods_traffic_to: str = Field(alias='goodS_TRAFFIC_TO', min_length=1)
    """Bağlamanın giriş ölkəsi. Həmişə Azərbaycan (`031`) olmalıdır"""

    shop_type: str = Field(alias='shoP_TYPE')
    """Mağazanın tipi"""

    goods_list: list[CarriersGoods] = Field(alias='goodsList', max_length=40)
    """Bağlamadakı mallar (listdə maksimum 40 mal ola bilər)"""

    quantity_of_goods: str | None = Field(default=None, alias='quantitY_OF_GOODS')
    """Bağlamanın sayı"""


class CarriersEditData(BaseSchema):
    """Göndərilmiş bağlamanın dəyişdiriləcək məlumatları.

    `tracking_no`-dan başqa bütün field-lər opsionaldır: yalnız verilən field-lər
    sorğuya daxil edilir.
    """

    tracking_no: str = Field(alias='trackinG_NO', max_length=50, min_length=1)
    """Bağlamanın Track ID-si"""

    quantity_of_goods: str | None = Field(default=None, alias='quantitY_OF_GOODS')
    """Bağlamanın sayı"""

    phone: str | None = Field(default=None, max_length=30, min_length=5)
    """Bağlama sahibinin telefon nömrəsi"""

    export_name: str | None = Field(default=None, alias='ixraC_NAME', max_length=100)
    """Bağlamanın alış ünvanı və ya göndərən"""

    export_address: str | None = Field(default=None, alias='ixraC_ADRESS', max_length=200)
    """Göndərənin ünvanı"""

    goods_traffic_from: str | None = Field(default=None, alias='goodS_TRAFFIC_FR')
    """Bağlamanın çıxış ölkəsi"""

    goods_traffic_to: str | None = Field(default=None, alias='goodS_TRAFFIC_TO')
    """Bağlamanın giriş ölkəsi. Həmişə Azərbaycan (`031`) olmalıdır"""

    airwaybill: str | None = Field(default=None, max_length=60)
    """Aviaqaimə nömrəsi"""

    depesh_number: str | None = Field(default=None, alias='depesH_NUMBER', max_length=60)
    """Depeş nömrəsi"""


class CarriersCommercialPostData(BaseSchema):
    """Kommersiya məqsədli göndərişin məlumatları"""

    direction: Direction
    """Bağlamanın istiqaməti"""

    tracking_no: str = Field(alias='trackinG_NO', max_length=50, min_length=1)
    """Bağlamanın Track ID-si"""

    transport_costs: str = Field(alias='transP_COSTS')
    """Bağlamanın daşınma xərcləri"""

    weight_goods: str = Field(alias='weighT_GOODS')
    """Bağlamanın çəkisi"""

    invoice_price: str = Field(alias='invoyS_PRICE')
    """Bağlamanın qiyməti"""

    currency_type: str = Field(alias='currencY_TYPE', min_length=1)
    """Bağlamanın qiymətinin daxil edildiyi valyuta"""

    import_name: str = Field(alias='idxaL_NAME', max_length=100, min_length=1)
    """Bağlama sahibinin adı"""

    import_address: str = Field(alias='idxaL_ADRESS', max_length=200, min_length=1)
    """Bağlama sahibinin ünvanı"""

    phone: str = Field(max_length=30, min_length=5)
    """Bağlama sahibinin telefon nömrəsi"""

    export_name: str = Field(alias='ixraC_NAME', max_length=100, min_length=1)
    """Bağlamanın alış ünvanı və ya göndərən"""

    export_address: str = Field(alias='ixraC_ADRESS', max_length=200, min_length=1)
    """Göndərənin ünvanı"""

    goods_traffic_from: str = Field(alias='goodS_TRAFFIC_FR', min_length=1)
    """Bağlamanın çıxış ölkəsi"""

    goods_traffic_to: str = Field(alias='goodS_TRAFFIC_TO', min_length=1)
    """Bağlamanın giriş ölkəsi. Həmişə Azərbaycan (`031`) olmalıdır"""

    airwaybill: str = Field(max_length=60, min_length=1)
    """Aviaqaimə nömrəsi"""

    shop_type: str = Field(alias='shoP_TYPE')
    """Mağazanın tipi"""

    goods_list: list[CarriersGoods] = Field(alias='goodsList', max_length=40)
    """Bağlamadakı mallar (listdə maksimum 40 mal ola bilər)"""

    quantity_of_goods: str | None = Field(default=None, alias='quantitY_OF_GOODS')
    """Bağlamanın sayı"""

    document_type: DocumentType | None = Field(default=None, alias='documenT_TYPE')
    """Bağlama sahibinin sənədinin tipi"""

    fin: str | None = Field(default=None, max_length=30)
    """Bağlama sahibinin FİN kodu"""

    voen: str | None = Field(default=None, max_length=10)
    """Şirkətin VÖEN-i"""

    depesh_number: str | None = Field(default=None, alias='depesH_NUMBER', max_length=60)
    """Depeş nömrəsi"""


class CarriersAzerPostData(BaseSchema):
    """Azərpoçtun anbarına daxil olan kommersiya məqsədli göndərişin məlumatları"""

    direction: Direction
    """Bağlamanın istiqaməti"""

    tracking_no: str = Field(alias='trackinG_NO', max_length=50, min_length=1)
    """Bağlamanın Track ID-si"""

    transport_costs: str = Field(alias='transP_COSTS')
    """Bağlamanın daşınma xərcləri"""

    weight_goods: str = Field(alias='weighT_GOODS')
    """Bağlamanın çəkisi"""

    invoice_price: str = Field(alias='invoyS_PRICE')
    """Bağlamanın qiyməti"""

    currency_type: str = Field(alias='currencY_TYPE', min_length=1)
    """Bağlamanın qiymətinin daxil edildiyi valyuta"""

    import_name: str = Field(alias='idxaL_NAME', max_length=100, min_length=1)
    """Bağlama sahibinin adı"""

    import_address: str = Field(alias='idxaL_ADRESS', max_length=200, min_length=1)
    """Bağlama sahibinin ünvanı"""

    phone: str = Field(max_length=30, min_length=5)
    """Bağlama sahibinin telefon nömrəsi"""

    export_name: str = Field(alias='ixraC_NAME', max_length=100, min_length=1)
    """Bağlamanın alış ünvanı və ya göndərən"""

    export_address: str = Field(alias='ixraC_ADRESS', max_length=200, min_length=1)
    """Göndərənin ünvanı"""

    goods_traffic_from: str = Field(alias='goodS_TRAFFIC_FR', min_length=1)
    """Bağlamanın çıxış ölkəsi"""

    goods_traffic_to: str = Field(alias='goodS_TRAFFIC_TO', min_length=1)
    """Bağlamanın giriş ölkəsi. Həmişə Azərbaycan (`031`) olmalıdır"""

    shop_type: str = Field(alias='shoP_TYPE')
    """Mağazanın tipi"""

    goods_list: list[CarriersGoods] = Field(alias='goodsList', max_length=40)
    """Bağlamadakı mallar (listdə maksimum 40 mal ola bilər)"""

    quantity_of_goods: str | None = Field(default=None, alias='quantitY_OF_GOODS')
    """Bağlamanın sayı"""

    voen: str | None = Field(default=None, max_length=10)
    """Şirkətin VÖEN-i"""


class DeclarationRef(BaseSchema):
    """Bəyannamə nömrəsi ilə göstərilən müraciət"""

    reg_number: str = Field(alias='regNumber', min_length=1)
    """Bağlamaya yazılan bəyannamənin nömrəsi"""


class CarriersParcelAccept(BaseSchema):
    """Qutuya yığılan bağlama"""

    reg_number: str = Field(alias='regNumber', max_length=20, min_length=1)
    """Bağlamaya yazılan bəyannamənin nömrəsi"""

    tracking_number: str = Field(alias='trackingNumber', max_length=50, min_length=1)
    """Bağlamanın Track ID-si"""


class CarriersParcel(BaseSchema):
    """Yalnız Track ID ilə göstərilən bağlama"""

    tracking_number: str = Field(alias='trackingNumber', max_length=50, min_length=1)
    """Bağlamanın Track ID-si"""


class DepeshParcel(BaseSchema):
    """Depeş göndərilən bağlama"""

    reg_number: str = Field(alias='regNumber', max_length=20, min_length=1)
    """Bağlamaya yazılan bəyannamənin nömrəsi"""

    tracking_number: str = Field(alias='trackingNumber', max_length=50, min_length=1)
    """Bağlamanın Track ID-si"""

    air_waybill: str = Field(alias='airWaybill', max_length=60, min_length=1)
    """Aviaqaimə nömrəsi"""

    depesh_number: str = Field(alias='depeshNumber', max_length=60, min_length=1)
    """Depeş nömrəsi"""

    customs_code: str = Field(alias='customsCode', max_length=20, min_length=1)
    """Gömrük orqanının kodu"""


class PersonalInfo(BaseSchema):
    """Bəyannamə sahibinin (alıcının) məlumatları"""

    name: str = Field(min_length=1)
    """Ad"""

    surname: str | None = None
    """Soyad"""

    father_name: str | None = Field(default=None, alias='fatherName')
    """Ata adı"""

    nationality: str | None = None
    """Vətəndaşlıq kodu"""

    nationality_name: str | None = Field(default=None, alias='nationalityName')
    """Vətəndaşlığın adı"""

    doc_no: str | None = Field(default=None, alias='docNo')
    """FİN kod"""

    birth_date: str | None = Field(default=None, alias='birthDate')
    """Doğum tarixi"""

    phone_number: str | None = Field(default=None, alias='phoneNumber')
    """Telefon nömrəsi"""

    passport_no: str | None = Field(default=None, alias='passportNo')
    """Pasport nömrəsi"""


class Sender(BaseSchema):
    """Göndərənin (daşıyıcının) məlumatları"""

    direction: Direction | int
    """Bağlamanın istiqaməti. Bu schema-da DGK `integer` gözlədiyi üçün
    `Direction` verilsə belə, sorğuya rəqəm kimi göndərilir."""

    carrier_company: str = Field(alias='carrierCompany')
    """Daşıyıcı şirkət"""

    name: str = Field(max_length=100, min_length=1)
    """Göndərənin adı"""

    tracking_id: str = Field(alias='trackingId', max_length=50, min_length=1)
    """Bağlamanın Track ID-si"""

    company_name: str | None = Field(default=None, alias='companyName')
    """Şirkətin adı"""

    is_local_company: bool | None = Field(default=None, alias='isLocalCompany')
    """Şirkət yerli şirkətdirmi"""

    country: str | None = None
    """Ölkə kodu"""

    country_name: str | None = Field(default=None, alias='countryName')
    """Ölkənin adı"""

    @field_serializer('direction')
    def _serialize_direction(self, value: Direction | int) -> int:
        """`Direction` (str enum) verilsə də, DGK bu field-də `integer` gözləyir."""
        return int(value)


class ECommerceGoods(BaseSchema):
    """Bəyannaməyə daxil edilən mal"""

    goods_id: str = Field(alias='goodsId')
    """Malın aid olduğu alt qrupun ID-si"""

    invoice_price: float = Field(alias='invoicePrice', ge=0.05, le=99999999)
    """Malın dəyəri"""

    currency_type: str = Field(alias='currencyType', min_length=1)
    """Valyutası"""

    quantity: str = Field(min_length=1)
    """Malın miqdarı"""

    sb_goods_id: str | None = Field(default=None, alias='sbGoodsId')
    """Malın aid olduğu alt-alt qrupun ID-si"""

    quantity_unit: str | None = Field(default=None, alias='quantityUnit')
    """Ölçü vahidi"""

    rate: str | None = None
    """Tarif dərəcəsi"""

    tracking_id: str | None = Field(default=None, alias='trackingId')
    """Bağlamanın Track ID-si"""

    shipping_cost: float | None = Field(default=None, alias='shippingCost')
    """Daşınma xərci"""

    recalc_invoice_price_usd: float | None = Field(default=None, alias='recalcInvoicePriceUsd')
    """Yenidən hesablanmış dəyər (USD)"""


class Returned(BaseSchema):
    """Geri qaytarılan mallar haqqında məlumat"""

    has_returned_goods: bool | None = Field(default=None, alias='hasReturnedGoods')
    """Geri qaytarılan mal varmı"""

    reference_tracking_id: str | None = Field(
        default=None,
        alias='referenceTrackingId',
        max_length=50,
    )
    """Əvvəlki bağlamanın Track ID-si"""

    returned_goods_ids: list[int] | None = Field(default=None, alias='returnedGoodsIds')
    """Geri qaytarılan malların ID-ləri"""


# ------------------------------------------------------------------------------------------------ #
#  Sorğu (payload) modelləri                                                                       #
# ------------------------------------------------------------------------------------------------ #


class PingRequestSchema(PayloadBaseModel):
    """`ping` sorğusunun payload-u (boşdur)"""


class DeclareRequestSchema(PayloadBaseModel):
    """`declare` sorğusunun payload-u"""

    packages: list[CarriersMainData] = Field(max_length=200)
    """Bir sorğuda maksimum 200 bağlama göndərilə bilər"""


class UpdateDeclaredRequestSchema(PayloadBaseModel):
    """`update_declared` sorğusunun payload-u"""

    packages: list[CarriersEditData] = Field(max_length=200)
    """Bir sorğuda maksimum 200 bağlama göndərilə bilər"""


class DeclareCommercialRequestSchema(PayloadBaseModel):
    """`declare_commercial` sorğusunun payload-u"""

    packages: list[CarriersCommercialPostData] = Field(max_length=200)
    """Bir sorğuda maksimum 200 bağlama göndərilə bilər"""


class DeclareAzerpostRequestSchema(PayloadBaseModel):
    """`declare_azerpost` sorğusunun payload-u"""

    packages: list[CarriersAzerPostData] = Field(max_length=200)
    """Bir sorğuda maksimum 200 bağlama göndərilə bilər"""


class RemoveDeclaredRequestSchema(PayloadBaseModel):
    """`remove_declared` sorğusunun payload-u"""

    URL_PARAM_FIELDS = {'tracking_id'}

    tracking_id: str
    """Silinəcək bağlamanın Track ID-si"""


class GetCompanyDeclaredRequestSchema(PayloadBaseModel, BaseSchema):
    """`get_company_declared` sorğusunun payload-u"""

    URL_PARAM_FIELDS = {'offset', 'limit'}

    offset: int = Field(ge=0)
    """Neçənci elementdən başlayaraq gətirilsin"""

    limit: int = Field(ge=1, le=100)
    """Neçə element gətirilsin (maksimum 100 — bax: `ResponseCode.LIMIT_TOO_LARGE`)"""

    date_from: str | None = Field(default=None, alias='dateFrom')
    """Tarix intervalının başlama tarixi"""

    date_to: str | None = Field(default=None, alias='dateTo')
    """Tarix intervalının son tarixi"""

    document_number: str | None = Field(default=None, alias='documentNumber')
    """Bağlama sahibinin FİN kodu"""

    tracking_number: str | None = Field(default=None, alias='trackingNumber')
    """Bağlamanın Track ID-si"""

    status: str | None = None
    """Bağlamanın statusu (bax: `PackageStatus`)"""

    package_type: PackageType | None = Field(default=None, alias='packagE_TYPE')
    """Bağlamanın tipi"""


class AirwaybillPackagesRequestSchema(PayloadBaseModel, BaseSchema):
    """`get_airwaybill_packages` sorğusunun payload-u"""

    air_waybill: str = Field(alias='airWaybill', max_length=60, min_length=1)
    """Aviaqaimə nömrəsi"""

    depesh_number: str | None = Field(default=None, alias='depeshNumber', max_length=60)
    """Depeş nömrəsi"""


class CustomsOperationsRequestSchema(PayloadBaseModel):
    """`get_customs_operations` sorğusunun payload-u"""

    URL_PARAM_FIELDS = {'airwaybill'}

    airwaybill: str
    """Aviaqaimə nömrəsi"""


class GetUserDeclarationsRequestSchema(PayloadBaseModel, BaseSchema):
    """`get_user_declared` və `get_user_deleted` sorğularının payload-u"""

    URL_PARAM_FIELDS = {'offset', 'limit'}

    offset: int = Field(ge=0)
    """Neçənci elementdən başlayaraq gətirilsin"""

    limit: int = Field(ge=1, le=100)
    """Neçə element gətirilsin (maksimum 100 — bax: `ResponseCode.LIMIT_TOO_LARGE`)"""

    date_from: str | None = Field(default=None, alias='dateFrom')
    """Tarix intervalının başlama tarixi"""

    date_to: str | None = Field(default=None, alias='dateTo')
    """Tarix intervalının son tarixi"""

    document_number: str | None = Field(default=None, alias='documentNumber')
    """Bağlama sahibinin FİN kodu"""

    tracking_number: str | None = Field(default=None, alias='trackingNumber')
    """Bağlamanın Track ID-si"""

    status: str | None = None
    """Bəyannamənin statusu (bax: `DeclarationStatus`)"""


class ApproveSearchRequestSchema(PayloadBaseModel):
    """`approve_search` sorğusunun payload-u"""

    declarations: list[DeclarationRef]
    """Uğurla əlavə edildiyi təsdiqlənən bəyannamələr"""


class AddToBoxRequestSchema(PayloadBaseModel):
    """`add_to_box` sorğusunun payload-u"""

    parcels: list[CarriersParcelAccept]
    """Qutulara yığılan bağlamalar"""


class ParcelListRequestSchema(PayloadBaseModel):
    """`cancel_add_to_box` və `cancel_depesh` sorğularının payload-u"""

    parcels: list[CarriersParcel]
    """Əməliyyatı ləğv ediləcək bağlamalar"""


class DepeshRequestSchema(PayloadBaseModel):
    """`depesh` sorğusunun payload-u"""

    parcels: list[DepeshParcel]
    """Şirkət anbarından çıxıb Azərbaycana göndərilən bağlamalar"""


class GoodsGroupListRequestSchema(PayloadBaseModel):
    """`goods_group_list` sorğusunun payload-u (boşdur)"""


class DeclareAsUserRequestSchema(PayloadBaseModel, BaseSchema):
    """`declare_as_user` sorğusunun payload-u (yalnız test mühiti)"""

    declaration_number: str | None = Field(default=None, alias='declarationNumber')
    """Bəyannamənin nömrəsi"""

    receiver: PersonalInfo | None = None
    """Bəyannamə sahibi"""

    sender: Sender | None = None
    """Göndərən"""

    goods_list: list[ECommerceGoods] | None = Field(default=None, alias='goodsList')
    """Bəyannamədəki mallar"""

    returned: Returned | None = None
    """Geri qaytarılan mallar"""


class UndeclareAsUserRequestSchema(PayloadBaseModel):
    """`undeclare_as_user` sorğusunun payload-u (yalnız test mühiti)"""

    URL_PARAM_FIELDS = {'declaration_no', 'doc_no'}

    declaration_no: str
    """Bəyannamənin nömrəsi"""

    doc_no: str
    """Bağlama sahibinin FİN kodu"""
