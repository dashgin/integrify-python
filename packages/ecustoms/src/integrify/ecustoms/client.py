from collections.abc import Callable, Coroutine
from enum import Enum
from typing import TYPE_CHECKING, Any, Generic, overload

from integrify.api import APIClient, APIPayloadHandler, _Async, _Mode, _Sync
from integrify.ecustoms import env
from integrify.ecustoms.handlers import (
    AddToBoxPayloadHandler,
    AirwaybillPackagesPayloadHandler,
    ApproveSearchPayloadHandler,
    CustomsOperationsPayloadHandler,
    DeclareAsUserPayloadHandler,
    DeclareAzerpostPayloadHandler,
    DeclareCommercialPayloadHandler,
    DeclarePayloadHandler,
    DepeshPayloadHandler,
    GetCompanyDeclaredPayloadHandler,
    GetUserDeclaredPayloadHandler,
    GetUserDeletedPayloadHandler,
    GoodsGroupListPayloadHandler,
    ParcelListPayloadHandler,
    PingPayloadHandler,
    RemoveDeclaredPayloadHandler,
    UndeclareAsUserPayloadHandler,
    UpdateDeclaredPayloadHandler,
)
from integrify.ecustoms.schemas.enums import CarriersDataType, PackageType, RequestSource
from integrify.ecustoms.schemas.request import (
    CarriersAzerPostData,
    CarriersCommercialPostData,
    CarriersEditData,
    CarriersMainData,
    CarriersParcel,
    CarriersParcelAccept,
    DeclarationRef,
    DepeshParcel,
    ECommerceGoods,
    PersonalInfo,
    Returned,
    Sender,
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
from integrify.schemas import APIResponse
from integrify.utils import UNSET as _UNSET
from integrify.utils import Unset as Unsettable


class ECustomsClientClass(APIClient, Generic[_Mode]):
    """E-Customs (DGK Carriers V4) sorğuları üçün baza class"""

    def __init__(
        self,
        name='ECustoms',
        base_url=env.API.BASE_URL,
        default_handler=None,
        sync=True,
        dry=False,
        lang: str = env.ECUSTOMS_LANG,
    ):
        """
        Args:
            name: Klient adı. Logging üçün istifadə olunur.
            base_url: API-nin əsas (kök) url-i.
            default_handler: Default API handler.
            sync: Sync (True) və ya Async (False) klient seçimi.
            dry: Sorğu göndərmək əvəzinə göndəriləcək datanı qaytarmaq üçün.
            lang: Cavabların (xüsusilə xəta mesajlarının) dili (`lang` header-i).
        """
        super().__init__(name, base_url, default_handler, sync, dry)

        self.lang = lang
        """Bütün sorğulara əlavə edilən `lang` header-inin dəyəri"""

        self.add_url('ping', env.API.PING, verb='GET')
        self.add_handler('ping', PingPayloadHandler)

        self.add_url('declare', env.API.DECLARE, verb='POST')
        self.add_handler('declare', DeclarePayloadHandler)

        self.add_url('update_declared', env.API.DECLARE, verb='PUT')
        self.add_handler('update_declared', UpdateDeclaredPayloadHandler)

        self.add_url('declare_commercial', env.API.DECLARE_COMMERCIAL, verb='POST')
        self.add_handler('declare_commercial', DeclareCommercialPayloadHandler)

        self.add_url('declare_azerpost', env.API.DECLARE_AZERPOST, verb='POST')
        self.add_handler('declare_azerpost', DeclareAzerpostPayloadHandler)

        self.add_url('remove_declared', env.API.REMOVE_DECLARED, verb='DELETE')
        self.add_handler('remove_declared', RemoveDeclaredPayloadHandler)

        self.add_url('get_company_declared', env.API.GET_COMPANY_DECLARED, verb='POST')
        self.add_handler('get_company_declared', GetCompanyDeclaredPayloadHandler)

        self.add_url('get_airwaybill_packages', env.API.GET_AIRWAYBILL_PACKAGES, verb='POST')
        self.add_handler('get_airwaybill_packages', AirwaybillPackagesPayloadHandler)

        self.add_url('get_customs_operations', env.API.GET_CUSTOMS_OPERATIONS, verb='GET')
        self.add_handler('get_customs_operations', CustomsOperationsPayloadHandler)

        self.add_url('get_user_declared', env.API.GET_USER_DECLARED, verb='POST')
        self.add_handler('get_user_declared', GetUserDeclaredPayloadHandler)

        self.add_url('get_user_deleted', env.API.GET_USER_DELETED, verb='POST')
        self.add_handler('get_user_deleted', GetUserDeletedPayloadHandler)

        self.add_url('approve_search', env.API.APPROVE_SEARCH, verb='POST')
        self.add_handler('approve_search', ApproveSearchPayloadHandler)

        self.add_url('add_to_box', env.API.ADD_TO_BOX, verb='POST')
        self.add_handler('add_to_box', AddToBoxPayloadHandler)

        self.add_url('cancel_add_to_box', env.API.CANCEL_ADD_TO_BOX, verb='POST')
        self.add_handler('cancel_add_to_box', ParcelListPayloadHandler)

        self.add_url('depesh', env.API.DEPESH, verb='POST')
        self.add_handler('depesh', DepeshPayloadHandler)

        self.add_url('cancel_depesh', env.API.CANCEL_DEPESH, verb='POST')
        self.add_handler('cancel_depesh', ParcelListPayloadHandler)

        self.add_url('goods_group_list', env.API.GOODS_GROUP_LIST, verb='GET')
        self.add_handler('goods_group_list', GoodsGroupListPayloadHandler)

        # Yalnız test mühitində işləyən köməkçi sorğular
        self.add_url('declare_as_user', env.API.DECLARE_AS_USER, verb='POST')
        self.add_handler('declare_as_user', DeclareAsUserPayloadHandler)

        self.add_url('undeclare_as_user', env.API.UNDECLARE_AS_USER, verb='POST')
        self.add_handler('undeclare_as_user', UndeclareAsUserPayloadHandler)

    def _build_request_lambda(
        self,
        func: Callable,
        url: str,
        verb: str,
        handler: APIPayloadHandler,
    ) -> Callable:
        """DGK API-də bəzi parametrlər body-də yox, header-də göndərilir.

        Handler-in `header_fields` mapping-ində göstərilən parametrlər `**kwds`-dən
        çıxarılıb header-ə köçürülür; `lang` header-i isə bütün sorğulara əlavə olunur.
        """
        header_fields: dict[str, str] = getattr(handler, 'header_fields', {})

        def request(*args: Any, **kwds: Any) -> Any:
            headers: dict[str, str] = {'lang': self.lang}

            for kwd_name, header_name in header_fields.items():
                value = kwds.pop(kwd_name, _UNSET)

                if value is _UNSET or value is None:
                    continue

                headers[header_name] = value.value if isinstance(value, Enum) else str(value)

            headers.update(kwds.pop('headers', None) or {})

            return func(
                url,
                verb,
                handler,
                *(arg for arg in args if arg is not _UNSET),
                headers=headers,
                **{k: v for k, v in kwds.items() if v is not _UNSET},
            )

        return request

    if TYPE_CHECKING:
        # pylint: disable=missing-function-docstring,unused-argument

        @overload
        def ping(self: 'ECustomsClientClass[_Sync]') -> APIResponse[dict]:
            """Servisin işlək olmasının yoxlanılması

            **Endpoint:** */api/v4/carriers/Ping*

            Example:
                ```python
                from integrify.ecustoms import ECustomsClient

                ECustomsClient.ping()
                ```

            Sorğu uğurlu olarsa, `status_code` 200 qayıdır.
            """

        @overload
        def ping(
            self: 'ECustomsClientClass[_Async]',
        ) -> Coroutine[Any, Any, APIResponse[dict]]: ...
        def ping(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def declare(
            self: 'ECustomsClientClass[_Sync]',
            packages: list[CarriersMainData | dict[str, Any]],
        ) -> APIResponse[BaseResponseSchema]:
            """Anbara daxil olan bağlamaların DGK-da qeydiyyata alınması

            **Endpoint:** *POST /api/v4/carriers*

            Example:
                ```python
                from integrify.ecustoms import ECustomsClient

                ECustomsClient.declare(
                    packages=[
                        {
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
                    ]
                )
                ```

            **Cavab formatı**: [`BaseResponseSchema`][integrify.ecustoms.schemas.response.BaseResponseSchema]

            Bir sorğuda maksimum 200 bağlama göndərilə bilər. Bir və ya bir neçə bağlamada
            xəta olsa belə, digər bağlamalar əlavə edilir və sonda hər bağlama üçün müvafiq
            response kodu qayıdır.

            Args:
                packages: Bağlamaların siyahısı (maksimum 200 ədəd).
            """  # noqa: E501

        @overload
        def declare(
            self: 'ECustomsClientClass[_Async]',
            packages: list[CarriersMainData | dict[str, Any]],
        ) -> Coroutine[Any, Any, APIResponse[BaseResponseSchema]]: ...
        def declare(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def update_declared(
            self: 'ECustomsClientClass[_Sync]',
            packages: list[CarriersEditData | dict[str, Any]],
        ) -> APIResponse[BaseResponseSchema]:
            """Göndərilmiş bağlamaların məlumatlarının dəyişdirilməsi

            **Endpoint:** *PUT /api/v4/carriers*

            Example:
                ```python
                from integrify.ecustoms import ECustomsClient

                ECustomsClient.update_declared(
                    packages=[{'tracking_no': 'TRACK-00001', 'phone': '994501234567'}]
                )
                ```

            **Cavab formatı**: [`BaseResponseSchema`][integrify.ecustoms.schemas.response.BaseResponseSchema]

            `tracking_no`-dan başqa yalnız verilən field-lər göndərilir. Bir sorğuda
            maksimum 200 bağlama göndərilə bilər.

            Args:
                packages: Dəyişdiriləcək bağlamaların siyahısı (maksimum 200 ədəd).
            """  # noqa: E501

        @overload
        def update_declared(
            self: 'ECustomsClientClass[_Async]',
            packages: list[CarriersEditData | dict[str, Any]],
        ) -> Coroutine[Any, Any, APIResponse[BaseResponseSchema]]: ...
        def update_declared(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def declare_commercial(
            self: 'ECustomsClientClass[_Sync]',
            packages: list[CarriersCommercialPostData | dict[str, Any]],
        ) -> APIResponse[BaseResponseSchema]:
            """Kommersiya məqsədli bağlamaların DGK-da qeydiyyata alınması

            **Endpoint:** *POST /api/v4/carriers/commercial*

            Example:
                ```python
                from integrify.ecustoms import ECustomsClient

                ECustomsClient.declare_commercial(packages=[...])
                ```

            **Cavab formatı**: [`BaseResponseSchema`][integrify.ecustoms.schemas.response.BaseResponseSchema]

            Adi bağlamadan fərqli olaraq, `airwaybill` (aviaqaimə nömrəsi) məcburidir.
            Bir sorğuda maksimum 200 bağlama göndərilə bilər.

            Args:
                packages: Kommersiya bağlamalarının siyahısı (maksimum 200 ədəd).
            """  # noqa: E501

        @overload
        def declare_commercial(
            self: 'ECustomsClientClass[_Async]',
            packages: list[CarriersCommercialPostData | dict[str, Any]],
        ) -> Coroutine[Any, Any, APIResponse[BaseResponseSchema]]: ...
        def declare_commercial(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def declare_azerpost(
            self: 'ECustomsClientClass[_Sync]',
            packages: list[CarriersAzerPostData | dict[str, Any]],
        ) -> APIResponse[BaseResponseSchema]:
            """Azərpoçtun anbarına daxil olan bağlamaların qeydiyyata alınması

            **Endpoint:** *POST /api/v4/carriers/azerpost*

            Example:
                ```python
                from integrify.ecustoms import ECustomsClient

                ECustomsClient.declare_azerpost(packages=[...])
                ```

            **Cavab formatı**: [`BaseResponseSchema`][integrify.ecustoms.schemas.response.BaseResponseSchema]

            Bir sorğuda maksimum 200 bağlama göndərilə bilər.

            Args:
                packages: Azərpoçt bağlamalarının siyahısı (maksimum 200 ədəd).
            """  # noqa: E501

        @overload
        def declare_azerpost(
            self: 'ECustomsClientClass[_Async]',
            packages: list[CarriersAzerPostData | dict[str, Any]],
        ) -> Coroutine[Any, Any, APIResponse[BaseResponseSchema]]: ...
        def declare_azerpost(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def remove_declared(
            self: 'ECustomsClientClass[_Sync]',
            tracking_id: str,
        ) -> APIResponse[BaseResponseSchema]:
            """Göndərilmiş bağlamanın Track ID-yə görə silinməsi

            **Endpoint:** *DELETE /api/v4/carriers/{tracking_id}*

            Example:
                ```python
                from integrify.ecustoms import ECustomsClient

                ECustomsClient.remove_declared(tracking_id='TRACK-00001')
                ```

            **Cavab formatı**: [`BaseResponseSchema`][integrify.ecustoms.schemas.response.BaseResponseSchema]

            Müştəri göndərilmiş bağlamaya bəyannamə yazana qədər silmək mümkündür. Digər
            hallarda isə edilmiş əməliyyatları geri çəkərək (bax: `cancel_depesh`,
            `cancel_add_to_box`) və müştəri bəyanı siləndən sonra bağlamanı silmək olar.

            Args:
                tracking_id: Silinəcək bağlamanın Track ID-si.
            """  # noqa: E501

        @overload
        def remove_declared(
            self: 'ECustomsClientClass[_Async]',
            tracking_id: str,
        ) -> Coroutine[Any, Any, APIResponse[BaseResponseSchema]]: ...
        def remove_declared(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def get_company_declared(
            self: 'ECustomsClientClass[_Sync]',
            offset: int,
            limit: int,
            date_from: Unsettable[str] = _UNSET,
            date_to: Unsettable[str] = _UNSET,
            document_number: Unsettable[str] = _UNSET,
            tracking_number: Unsettable[str] = _UNSET,
            status: Unsettable[str] = _UNSET,
            package_type: Unsettable[PackageType] = _UNSET,
        ) -> APIResponse[list[CarriersFullDataSchema]]:
            """Şirkətin əlavə etdiyi bağlamaların alınması

            **Endpoint:** *POST /api/v4/carriers/carriersposts/{offset}/{limit}*

            Example:
                ```python
                from integrify.ecustoms import ECustomsClient

                ECustomsClient.get_company_declared(
                    offset=0,
                    limit=100,
                    date_from='2026-08-01',
                    date_to='2026-08-17',
                )
                ```

            **Cavab formatı**: list[[`CarriersFullDataSchema`][integrify.ecustoms.schemas.response.CarriersFullDataSchema]]

            Tarix aralığı və `tracking_number`/`document_number` seçilmədikdə yalnız statusu
            `0` olan (yeni əlavə edilmiş) bağlamalar qayıdır.

            Args:
                offset: Neçənci elementdən başlayaraq gətirilsin.
                limit: Neçə element gətirilsin.
                date_from: Tarix intervalının başlama tarixi.
                date_to: Tarix intervalının son tarixi.
                document_number: Bağlama sahibinin FİN kodu.
                tracking_number: Bağlamanın Track ID-si.
                status: Bağlamanın statusu (bax: `PackageStatus`).
                package_type: Bağlamanın tipi.
            """  # noqa: E501

        @overload
        def get_company_declared(
            self: 'ECustomsClientClass[_Async]',
            offset: int,
            limit: int,
            date_from: Unsettable[str] = _UNSET,
            date_to: Unsettable[str] = _UNSET,
            document_number: Unsettable[str] = _UNSET,
            tracking_number: Unsettable[str] = _UNSET,
            status: Unsettable[str] = _UNSET,
            package_type: Unsettable[PackageType] = _UNSET,
        ) -> Coroutine[Any, Any, APIResponse[list[CarriersFullDataSchema]]]: ...
        def get_company_declared(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def get_airwaybill_packages(
            self: 'ECustomsClientClass[_Sync]',
            air_waybill: str,
            depesh_number: Unsettable[str] = _UNSET,
        ) -> APIResponse[list[CarriersDepeshInfoSchema]]:
            """Aviaqaimə üzrə depeş göndərilmiş bağlamaların alınması

            **Endpoint:** *POST /api/v4/carriers/airwaybillpackages*

            Example:
                ```python
                from integrify.ecustoms import ECustomsClient

                ECustomsClient.get_airwaybill_packages(air_waybill='123-45678901')
                ```

            **Cavab formatı**: list[[`CarriersDepeshInfoSchema`][integrify.ecustoms.schemas.response.CarriersDepeshInfoSchema]]

            Args:
                air_waybill: Aviaqaimə nömrəsi (məcburi).
                depesh_number: Depeş nömrəsi.
            """  # noqa: E501

        @overload
        def get_airwaybill_packages(
            self: 'ECustomsClientClass[_Async]',
            air_waybill: str,
            depesh_number: Unsettable[str] = _UNSET,
        ) -> Coroutine[Any, Any, APIResponse[list[CarriersDepeshInfoSchema]]]: ...
        def get_airwaybill_packages(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def get_customs_operations(
            self: 'ECustomsClientClass[_Sync]',
            airwaybill: str,
        ) -> APIResponse[AirwaybillOperationsSchema]:
            """Aviaqaimə üzrə gömrükdə aparılmış əməliyyatların alınması

            **Endpoint:** *GET /api/v4/carriers/airwaybilloperations/{airwaybill}*

            Example:
                ```python
                from integrify.ecustoms import ECustomsClient

                ECustomsClient.get_customs_operations(airwaybill='123-45678901')
                ```

            **Cavab formatı**: [`AirwaybillOperationsSchema`][integrify.ecustoms.schemas.response.AirwaybillOperationsSchema]

            Cavab boş qayıdarsa, heç bir əməliyyat aparılmayıb deməkdir.

            Args:
                airwaybill: Aviaqaimə nömrəsi.
            """  # noqa: E501

        @overload
        def get_customs_operations(
            self: 'ECustomsClientClass[_Async]',
            airwaybill: str,
        ) -> Coroutine[Any, Any, APIResponse[AirwaybillOperationsSchema]]: ...
        def get_customs_operations(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def get_user_declared(
            self: 'ECustomsClientClass[_Sync]',
            offset: int,
            limit: int,
            date_from: Unsettable[str] = _UNSET,
            date_to: Unsettable[str] = _UNSET,
            document_number: Unsettable[str] = _UNSET,
            tracking_number: Unsettable[str] = _UNSET,
            status: Unsettable[str] = _UNSET,
        ) -> APIResponse[list[DeclarationInfoSchema]]:
            """Vətəndaşların yazdığı bəyannamələrin alınması

            **Endpoint:** *POST /api/v4/carriers/declarations/{offset}/{limit}*

            Example:
                ```python
                from integrify.ecustoms import ECustomsClient

                ECustomsClient.get_user_declared(offset=0, limit=100)
                ```

            **Cavab formatı**: list[[`DeclarationInfoSchema`][integrify.ecustoms.schemas.response.DeclarationInfoSchema]]

            Tarix aralığı və `tracking_number`/`document_number` seçilmədikdə yalnız statusu
            `0` olan bəyannamələr qayıdır. Alınan bəyannamələr `approve_search` ilə
            təsdiqlənməlidir, əks halda növbəti sorğularda təkrar qayıdacaq.

            Args:
                offset: Neçənci elementdən başlayaraq gətirilsin.
                limit: Neçə element gətirilsin.
                date_from: Tarix intervalının başlama tarixi.
                date_to: Tarix intervalının son tarixi.
                document_number: Bağlama sahibinin FİN kodu.
                tracking_number: Bağlamanın Track ID-si.
                status: Bəyannamənin statusu (bax: `DeclarationStatus`).
            """  # noqa: E501

        @overload
        def get_user_declared(
            self: 'ECustomsClientClass[_Async]',
            offset: int,
            limit: int,
            date_from: Unsettable[str] = _UNSET,
            date_to: Unsettable[str] = _UNSET,
            document_number: Unsettable[str] = _UNSET,
            tracking_number: Unsettable[str] = _UNSET,
            status: Unsettable[str] = _UNSET,
        ) -> Coroutine[Any, Any, APIResponse[list[DeclarationInfoSchema]]]: ...
        def get_user_declared(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def get_user_deleted(
            self: 'ECustomsClientClass[_Sync]',
            offset: int,
            limit: int,
            date_from: Unsettable[str] = _UNSET,
            date_to: Unsettable[str] = _UNSET,
            document_number: Unsettable[str] = _UNSET,
            tracking_number: Unsettable[str] = _UNSET,
            status: Unsettable[str] = _UNSET,
        ) -> APIResponse[list[DeletedDeclarationSchema]]:
            """Vətəndaşların sildiyi bəyannamələrin alınması

            **Endpoint:** *POST /api/v4/carriers/deleteddeclarations/{offset}/{limit}*

            Example:
                ```python
                from integrify.ecustoms import ECustomsClient

                ECustomsClient.get_user_deleted(offset=0, limit=100)
                ```

            **Cavab formatı**: list[[`DeletedDeclarationSchema`][integrify.ecustoms.schemas.response.DeletedDeclarationSchema]]

            Alınan bəyannamələr `approve_search` (`data_type='DeletedDeclarations'`) ilə
            təsdiqlənməlidir.

            Args:
                offset: Neçənci elementdən başlayaraq gətirilsin.
                limit: Neçə element gətirilsin.
                date_from: Tarix intervalının başlama tarixi.
                date_to: Tarix intervalının son tarixi.
                document_number: Bağlama sahibinin FİN kodu.
                tracking_number: Bağlamanın Track ID-si.
                status: Bəyannamənin statusu.
            """  # noqa: E501

        @overload
        def get_user_deleted(
            self: 'ECustomsClientClass[_Async]',
            offset: int,
            limit: int,
            date_from: Unsettable[str] = _UNSET,
            date_to: Unsettable[str] = _UNSET,
            document_number: Unsettable[str] = _UNSET,
            tracking_number: Unsettable[str] = _UNSET,
            status: Unsettable[str] = _UNSET,
        ) -> Coroutine[Any, Any, APIResponse[list[DeletedDeclarationSchema]]]: ...
        def get_user_deleted(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def approve_search(
            self: 'ECustomsClientClass[_Sync]',
            declarations: list[DeclarationRef | dict[str, Any]],
            *,
            data_type: CarriersDataType,
        ) -> APIResponse[BaseResponseSchema]:
            """Axtarışdan qayıdan bəyannamələrin qəbul edildiyinin təsdiqlənməsi

            **Endpoint:** *POST /api/v4/carriers/approvesearch*

            Example:
                ```python
                from integrify.ecustoms import ECustomsClient
                from integrify.ecustoms.schemas.enums import CarriersDataType

                ECustomsClient.approve_search(
                    declarations=[{'reg_number': '6200919000004'}],
                    data_type=CarriersDataType.DECLARATIONS,
                )
                ```

            **Cavab formatı**: [`BaseResponseSchema`][integrify.ecustoms.schemas.response.BaseResponseSchema]

            Təsdiqlənməyən bəyannamələr `get_user_declared`/`get_user_deleted` sorğularında
            təkrar-təkrar qayıdır.

            Args:
                declarations: Təsdiqlənən bəyannamələr (`reg_number` siyahısı).
                data_type: Müraciətin tipi. `dataType` header-i kimi göndərilir.
            """  # noqa: E501

        @overload
        def approve_search(
            self: 'ECustomsClientClass[_Async]',
            declarations: list[DeclarationRef | dict[str, Any]],
            *,
            data_type: CarriersDataType,
        ) -> Coroutine[Any, Any, APIResponse[BaseResponseSchema]]: ...
        def approve_search(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def add_to_box(
            self: 'ECustomsClientClass[_Sync]',
            parcels: list[CarriersParcelAccept | dict[str, Any]],
        ) -> APIResponse[BaseResponseSchema]:
            """Malların qutulara yığılmasının təsdiqlənməsi

            **Endpoint:** *POST /api/v4/carriers/addtoboxes*

            Example:
                ```python
                from integrify.ecustoms import ECustomsClient

                ECustomsClient.add_to_box(
                    parcels=[{'reg_number': '6200919000004', 'tracking_number': 'TRACK-00001'}]
                )
                ```

            **Cavab formatı**: [`BaseResponseSchema`][integrify.ecustoms.schemas.response.BaseResponseSchema]

            Bu əməliyyatdan sonra bəyannamənin müştəri tərəfindən silinməsi deaktiv olur.

            Args:
                parcels: Qutulara yığılan bağlamalar.
            """  # noqa: E501

        @overload
        def add_to_box(
            self: 'ECustomsClientClass[_Async]',
            parcels: list[CarriersParcelAccept | dict[str, Any]],
        ) -> Coroutine[Any, Any, APIResponse[BaseResponseSchema]]: ...
        def add_to_box(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def cancel_add_to_box(
            self: 'ECustomsClientClass[_Sync]',
            parcels: list[CarriersParcel | dict[str, Any]],
        ) -> APIResponse[BaseResponseSchema]:
            """AddToBox əməliyyatının ləğv edilməsi

            **Endpoint:** *POST /api/v4/carriers/canceladdtoboxes*

            Example:
                ```python
                from integrify.ecustoms import ECustomsClient

                ECustomsClient.cancel_add_to_box(parcels=[{'tracking_number': 'TRACK-00001'}])
                ```

            **Cavab formatı**: [`BaseResponseSchema`][integrify.ecustoms.schemas.response.BaseResponseSchema]

            Bu əməliyyatı yalnız bağlama `addtobox` statusunda olduqda aparmaq mümkündür.

            Args:
                parcels: Əməliyyatı ləğv ediləcək bağlamalar.
            """  # noqa: E501

        @overload
        def cancel_add_to_box(
            self: 'ECustomsClientClass[_Async]',
            parcels: list[CarriersParcel | dict[str, Any]],
        ) -> Coroutine[Any, Any, APIResponse[BaseResponseSchema]]: ...
        def cancel_add_to_box(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def depesh(
            self: 'ECustomsClientClass[_Sync]',
            parcels: list[DepeshParcel | dict[str, Any]],
        ) -> APIResponse[BaseResponseSchema]:
            """Şirkət anbarından çıxıb Azərbaycana göndərilən bağlamaların bildirilməsi

            **Endpoint:** *POST /api/v4/carriers/depesh*

            Example:
                ```python
                from integrify.ecustoms import ECustomsClient

                ECustomsClient.depesh(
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
                ```

            **Cavab formatı**: [`BaseResponseSchema`][integrify.ecustoms.schemas.response.BaseResponseSchema]

            Args:
                parcels: Depeş göndərilən bağlamalar.
            """  # noqa: E501

        @overload
        def depesh(
            self: 'ECustomsClientClass[_Async]',
            parcels: list[DepeshParcel | dict[str, Any]],
        ) -> Coroutine[Any, Any, APIResponse[BaseResponseSchema]]: ...
        def depesh(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def cancel_depesh(
            self: 'ECustomsClientClass[_Sync]',
            parcels: list[CarriersParcel | dict[str, Any]],
        ) -> APIResponse[BaseResponseSchema]:
            """Depeş əməliyyatının ləğv edilməsi

            **Endpoint:** *POST /api/v4/carriers/canceldepesh*

            Example:
                ```python
                from integrify.ecustoms import ECustomsClient

                ECustomsClient.cancel_depesh(parcels=[{'tracking_number': 'TRACK-00001'}])
                ```

            **Cavab formatı**: [`BaseResponseSchema`][integrify.ecustoms.schemas.response.BaseResponseSchema]

            Bu əməliyyatı yalnız bağlama `depesh` statusunda olduqda aparmaq mümkündür.

            Args:
                parcels: Əməliyyatı ləğv ediləcək bağlamalar.
            """  # noqa: E501

        @overload
        def cancel_depesh(
            self: 'ECustomsClientClass[_Async]',
            parcels: list[CarriersParcel | dict[str, Any]],
        ) -> Coroutine[Any, Any, APIResponse[BaseResponseSchema]]: ...
        def cancel_depesh(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def goods_group_list(
            self: 'ECustomsClientClass[_Sync]',
        ) -> APIResponse[list[GoodsGroupSchema]]:
            """Sistemdə istifadə olunan mal qruplarının siyahısı

            **Endpoint:** *GET /api/v4/carriers/goodsgroupslist*

            Example:
                ```python
                from integrify.ecustoms import ECustomsClient

                ECustomsClient.goods_group_list()
                ```

            **Cavab formatı**: list[[`GoodsGroupSchema`][integrify.ecustoms.schemas.response.GoodsGroupSchema]]

            `is_deleted` `True` olan kateqoriyalar yeni mallar üçün göstərilməməlidir.
            """  # noqa: E501

        @overload
        def goods_group_list(
            self: 'ECustomsClientClass[_Async]',
        ) -> Coroutine[Any, Any, APIResponse[list[GoodsGroupSchema]]]: ...
        def goods_group_list(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def declare_as_user(
            self: 'ECustomsClientClass[_Sync]',
            declaration_number: Unsettable[str] = _UNSET,
            receiver: Unsettable[PersonalInfo | dict[str, Any]] = _UNSET,
            sender: Unsettable[Sender | dict[str, Any]] = _UNSET,
            goods_list: Unsettable[list[ECommerceGoods | dict[str, Any]]] = _UNSET,
            returned: Unsettable[Returned | dict[str, Any]] = _UNSET,
            *,
            request_source: Unsettable[RequestSource] = _UNSET,
            customs_code: Unsettable[str] = _UNSET,
        ) -> APIResponse[BaseResponseSchema]:
            """Bəyannamənin vətəndaş adından yazılması (**yalnız test mühiti**)

            **Endpoint:** *POST /api/v4/addDeclaration*

            ???+ warning
                Bu sorğu prod mühitində işləmir; yalnız inteqrasiyanı test etmək üçündür.

            Example:
                ```python
                from integrify.ecustoms import ECustomsClient

                ECustomsClient.declare_as_user(
                    receiver={'name': 'Ad', 'doc_no': '1ABCDEF'},
                    sender={
                        'direction': 1,
                        'carrier_company': 'Şirkət',
                        'name': 'amazon.com',
                        'tracking_id': 'TRACK-00001',
                    },
                )
                ```

            **Cavab formatı**: [`BaseResponseSchema`][integrify.ecustoms.schemas.response.BaseResponseSchema]

            Args:
                declaration_number: Bəyannamənin nömrəsi.
                receiver: Bəyannamə sahibinin məlumatları.
                sender: Göndərənin məlumatları.
                goods_list: Bəyannamədəki mallar.
                returned: Geri qaytarılan mallar haqqında məlumat.
                request_source: Sorğunun mənbəyi. `requestSource` header-i kimi göndərilir.
                customs_code: Gömrük orqanının kodu. `customsCode` header-i kimi göndərilir.
            """  # noqa: E501

        @overload
        def declare_as_user(
            self: 'ECustomsClientClass[_Async]',
            declaration_number: Unsettable[str] = _UNSET,
            receiver: Unsettable[PersonalInfo | dict[str, Any]] = _UNSET,
            sender: Unsettable[Sender | dict[str, Any]] = _UNSET,
            goods_list: Unsettable[list[ECommerceGoods | dict[str, Any]]] = _UNSET,
            returned: Unsettable[Returned | dict[str, Any]] = _UNSET,
            *,
            request_source: Unsettable[RequestSource] = _UNSET,
            customs_code: Unsettable[str] = _UNSET,
        ) -> Coroutine[Any, Any, APIResponse[BaseResponseSchema]]: ...
        def declare_as_user(self, *args: Any, **kwds: Any) -> Any: ...

        @overload
        def undeclare_as_user(
            self: 'ECustomsClientClass[_Sync]',
            declaration_no: str,
            doc_no: str,
            *,
            request_source: Unsettable[RequestSource] = _UNSET,
            customs_code: Unsettable[str] = _UNSET,
        ) -> APIResponse[BaseResponseSchema]:
            """Bəyannamənin vətəndaş adından silinməsi (**yalnız test mühiti**)

            **Endpoint:** *POST /api/v4/deleteDeclaration/{declaration_no}/{doc_no}*

            ???+ warning
                Bu sorğu prod mühitində işləmir; yalnız inteqrasiyanı test etmək üçündür.

            Example:
                ```python
                from integrify.ecustoms import ECustomsClient

                ECustomsClient.undeclare_as_user(
                    declaration_no='6200919000004',
                    doc_no='1ABCDEF',
                )
                ```

            **Cavab formatı**: [`BaseResponseSchema`][integrify.ecustoms.schemas.response.BaseResponseSchema]

            Args:
                declaration_no: Bəyannamənin nömrəsi.
                doc_no: Bağlama sahibinin FİN kodu.
                request_source: Sorğunun mənbəyi. `requestSource` header-i kimi göndərilir.
                customs_code: Gömrük orqanının kodu. `customsCode` header-i kimi göndərilir.
            """  # noqa: E501

        @overload
        def undeclare_as_user(
            self: 'ECustomsClientClass[_Async]',
            declaration_no: str,
            doc_no: str,
            *,
            request_source: Unsettable[RequestSource] = _UNSET,
            customs_code: Unsettable[str] = _UNSET,
        ) -> Coroutine[Any, Any, APIResponse[BaseResponseSchema]]: ...
        def undeclare_as_user(self, *args: Any, **kwds: Any) -> Any: ...


ECustomsClient: 'ECustomsClientClass[_Sync]' = ECustomsClientClass(sync=True)
ECustomsAsyncClient: 'ECustomsClientClass[_Async]' = ECustomsClientClass(sync=False)
