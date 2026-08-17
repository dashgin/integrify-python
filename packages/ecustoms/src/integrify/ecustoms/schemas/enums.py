from enum import Enum


class Direction(str, Enum):
    """Bağlamanın istiqaməti"""

    IMPORT = '1'
    """İdxal"""

    EXPORT = '2'
    """İxrac"""


class DocumentType(str, Enum):
    """Bağlama sahibinin sənəd tipi"""

    PIN_CODE = 'PinCode'
    """FİN kod"""

    PASSPORT_NUMBER = 'PassportNumber'
    """Xarici pasport nömrəsi"""


class PackageType(str, Enum):
    """Bağlamanın tipi"""

    POSTS = 'Posts'
    """Adi (qeyri-kommersiya) göndəriş"""

    COMMERCIAL_POSTS = 'CommercialPosts'
    """Kommersiya məqsədli göndəriş"""


class PackageStatus(str, Enum):
    """Bağlamanın statusu (`CarriersFullDataSchema.status`).

    Bu enum yalnız arayış (reference) üçündür — cavab schema-larında `status`
    field-i `str` kimi saxlanılır ki, DGK yeni status əlavə etdikdə validasiya
    xətası yaranmasın.
    """

    ADDED = '0'
    """Bağlama əlavə edilib"""

    DECLARED = '1'
    """Bəyannamə yazılıb"""

    ADDED_TO_BOX = '2'
    """AddToBox əməliyyatı edilib"""

    DEPESH_SENT = '3'
    """Depeş göndərilib"""

    REFUSED_IN_FAVOR_OF_STATE = '60'
    """Dövlət xeyrinə imtina olundu"""

    HELD_BY_CUSTOMS = '70'
    """Gömrük orqanı tərəfindən saxlanıldı"""

    RELEASED = '71'
    """Buraxılışı təmin edildi"""

    RETURNED = '72'
    """Geri qaytarıldı"""

    RELEASED_WITH_GB = '73'
    """GB ilə buraxılsın"""

    ETB_CANCELLED = '100'
    """ETB ləğv edildi"""


class AirwaybillStatus(int, Enum):
    """Aviaqaimənin statusu (`AirwaybillOperationsSchema.status`). Arayış üçün."""

    NO_OPERATION = 29
    """Əməliyyat aparılmayıb"""

    ENTERED_CUSTOMS_WAREHOUSE = 30
    """Gömrük anbarına daxil oldu"""

    CUSTOMS_CONTROL_STARTED = 55
    """Gömrük nəzarəti başladı"""

    GIVEN_TO_CARRIER_FOR_SORTING = 56
    """Çeşidlənmə üçün daşıyıcının sərəncamına verildi"""

    LEFT_CUSTOMS_WAREHOUSE = 57
    """Gömrük anbarını tərk etdi"""


class DeclarationStatus(str, Enum):
    """Bəyannamənin statusu (`DeclarationInfoSchema.receive_status`). Arayış üçün."""

    DECLARED = '0'
    """Bəyannamə yazılıb"""

    ADDED_TO_BOX = '1'
    """AddToBox əməliyyatı edilib"""

    DEPESH_SENT = '2'
    """Depeş göndərilib"""

    REFUSED_IN_FAVOR_OF_STATE = '60'
    """Dövlət xeyrinə imtina olundu"""

    HELD_BY_CUSTOMS = '70'
    """Gömrük orqanı tərəfindən saxlanıldı"""

    RELEASED = '71'
    """Buraxılışı təmin edildi"""

    RETURNED = '72'
    """Geri qaytarıldı"""

    RELEASED_WITH_GB = '73'
    """GB ilə buraxılsın"""

    ETB_CANCELLED = '100'
    """ETB ləğv edildi"""


class PayStatus(str, Enum):
    """Bəyannamənin limit/ödəniş statusu. Arayış üçün."""

    SHOULD_BE_PAID = '0'
    """Ödəniş olunmalıdır"""

    PAID = '1'
    """Ödənilib"""

    NOT_REQUIRED = '2'
    """Ödəniş tələb olunmur"""


class ApproveStatus(str, Enum):
    """Bəyannamənin response listdən çıxarılma statusu. Arayış üçün."""

    NOT_APPROVED = '0'
    """Approve edilməyib"""

    APPROVED = '1'
    """Approve edilib (yeni və düzəliş edilmiş bəyannamə üçün)"""

    APPROVED_DELETED = '2'
    """Approve edilib (silinmiş bəyannamə üçün)"""

    UPDATED = '3'
    """Düzəliş edilib"""


class CarriersDataType(str, Enum):
    """`approve_search` sorğusunda təsdiqlənən müraciətin tipi"""

    DECLARATIONS = 'Declarations'
    """Yeni və düzəliş edilmiş bəyannamələr"""

    DELETED_DECLARATIONS = 'DeletedDeclarations'
    """Silinmiş bəyannamələr"""


class RequestSource(str, Enum):
    """Sorğunun mənbəyi (yalnız test mühitindəki köməkçi sorğular üçün)"""

    MOBILE_APPLICATION = 'MobileApplication'
    ECUSTOMS = 'ECustoms'
    ANDROID = 'Android'
    IOS = 'Ios'
    KIOSK = 'Kiosk'
    CARRIER = 'Carrier'
    FOREIGN_MEDIA = 'ForeignMedia'


class ResponseCode(str, Enum):
    """DGK-nın qaytardığı cavab (xəta) kodları.

    Bu kodlar swagger faylında yoxdur — rəsmi dokumentasiyadakı cədvəldən götürülüb.
    Dəyərlər dokumentasiyada olduğu kimi 3 rəqəmli (`'009'`) saxlanılır; API-nin
    kodu rəqəm (`9`) və ya mətn (`'009'`) kimi qaytarmasından asılı olmayaraq
    [`parse`][integrify.ecustoms.schemas.enums.ResponseCode.parse] ilə oxuya bilərsiniz.
    """

    SUCCESS = '200'
    """OK"""

    ERROR_OCCURRED = '009'
    """Xəta baş verdi"""

    GOODS_ALREADY_ADDED = '015'
    """Bu mal artıq daxil edilib"""

    DATA_NOT_FOUND = '035'
    """Məlumat tapılmadı"""

    NO_PERMISSION = '036'
    """Sizin bu əməliyyata icazəniz yoxdur"""

    GOODS_NOT_OWNED_BY_COMPANY = '041'
    """Bu mal sizin şirkət tərəfindən daxil edilməyib. Silinə bilməz"""

    GOODS_NOT_FOUND_BY_TRACKING = '042'
    """Bu izləmə kodu ilə mal tapılmadı"""

    GOODS_HAS_OPERATIONS = '043'
    """Bu izləmə kodu ilə olan mal üzərində əməliyyat aparılıb. Silmək olmaz"""

    SEARCH_INTERVAL_TOO_LONG = '044'
    """Axtarış intervalı {0} gündən artıq ola bilməz"""

    DUPLICATE_TRACKING_NUMBER = '045'
    """Eyni izləmə kodu ilə birdən çox mal daxil edilib"""

    DECLARATION_NOT_OWNED_BY_COMPANY = '046'
    """Bu bəyannamə sizin şirkət tərəfindən daxil edilməyib. Silinə bilməz"""

    DECLARATION_NOT_PAID = '047'
    """Bu bəyannamənin ödənişi edilməyib. Əməliyyat aparıla bilməz"""

    OPERATION_ALREADY_DONE = '048'
    """Bağlama üzərində bu əməliyyat yerinə yetirilib"""

    DECLARATION_MISSING = '049'
    """Bağlamaya bəyannamə yazılmayıb. Bu əməliyyat yerinə yetirilə bilməz"""

    ADD_TO_BOX_MISSING = '050'
    """Bağlama üzərində AddToBox əməliyyatı aparılmayıb. Bu əməliyyat yerinə yetirilə bilməz"""

    DECLARATION_MISMATCH = '051'
    """Bəyannamə nömrəsi bu bağlamaya aid deyil. Əməliyyat yerinə yetirilə bilməz"""

    PACKAGES_HAVE_OPERATIONS = '052'
    """Bağlamalar üzərində əməliyyatlar aparıldı"""

    TOO_MANY_GOODS = '053'
    """Bir bağlamada 30-dan çox mal ola bilməz"""

    TOO_MANY_PACKAGES = '054'
    """Bir əməliyyatda 200-dən çox bağlama göndərilə bilməz"""

    TOO_MANY_PACKAGES_BULK = '055'
    """Bu əməliyyatda 800-dən çox bağlama göndərilə bilməz"""

    LIMIT_TOO_LARGE = '056'
    """Limit maksimum 100 olmalıdır"""

    DEPESH_NOT_SENT = '063'
    """Depeş göndərilməyib. Aviaqaimə nömrəsi və depeş nömrəsi üzərində dəyişiklik aparmaq olmaz"""

    NO_FIELDS_TO_UPDATE = '064'
    """Dəyişiklik edilməsi üçün ən az 1 field-ə məlumat əlavə edilməlidir"""

    NOT_IN_MAIN_BAG = '065'
    """Bağlama 'Əsas Kisədə' statusunda deyil. Bu əməliyyat yerinə yetirilə bilməz"""

    EMPTY_LIST = '066'
    """List boş göndərilə bilməz"""

    AIRWAYBILL_HAS_CUSTOMS_OPERATIONS = '068'
    """Aviaqaimə üzərində gömrük əməliyyatları aparılıb. Dəyişiklik aparmaq olmaz"""

    BAG_NOT_SENT = '069'
    """Bağlama 'Kisə göndərilib' statusunda deyil. Bu əməliyyat yerinə yetirilə bilməz"""

    AIRWAYBILL_IN_CUSTOMS_WAREHOUSE = '070'
    """Bağlamanın aid olduğu aviaqaimə gömrük anbarına daxil olub. Dəyişiklik etmək olmaz"""

    AIRWAYBILL_FLIGHT_IN_WAREHOUSE = '071'
    """Göndərdiyiniz aviaqaimə ilə olan reys gömrük anbarına daxil olub.
    Bu aviaqaiməyə mal əlavə etmək olmaz"""

    ADD_TO_BOX_TOO_SOON = '072'
    """Bağlamaya ETB yazıldıqdan sonra bir saat ərzində kisəyə qoymaq olmaz"""

    @property
    def numeric(self) -> int:
        """Kodun rəqəm forması (`'009'` -> `9`, `'200'` -> `200`)"""
        return int(self.value)

    @classmethod
    def parse(cls, code: 'str | int | None') -> 'ResponseCode | None':
        """Kodu rəqəm (`9`) və ya mətn (`'9'`, `'009'`) formasından oxuyur.

        Tanınmayan (və ya `None`) kod üçün `None` qaytarır — DGK yeni kod əlavə
        etdikdə kod sınmasın deyə exception atılmır.
        """
        if code is None:
            return None

        try:
            return cls(f'{int(code):03d}')
        except (TypeError, ValueError):
            return None


class ExceptionStatus(str, Enum):
    """Xəta növü (`ExceptionSchema.status`)"""

    ERROR = 'error'
    WARN = 'warn'
    INFO = 'info'
