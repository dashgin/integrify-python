from integrify.payriff.schemas.response import OrderInformationPayloadSchema


class CallbackDataSchema(OrderInformationPayloadSchema):
    """`callbackUrl`-ə gələn webhook body-sinin **təxmini** sxemi.

    ⚠️ Rəsmi dokumentasiya webhook body-sinin dəqiq formatını göstərmir — bu sxem
    `get_order_information()` cavabı ilə eyni forma əsaslanıb, çünki müşahidə etdiyimiz
    qədəri ilə ən doğru fərziyyə budur. Doğrulanana qədər **tam etibar etməyin**.

    ⚠️ Daha vacibi: Payriff bu sorğunu imzalamır. Hər kəs sizin `callbackUrl`-ə
    saxta `POST` göndərə bilər. Bu data-nı ödənişin sübutu kimi istifadə ETMƏYİN —
    yalnız "gedib yoxla" siqnalı kimi istifadə edib, `order_id`-ni götürüb
    `get_order_information()` ilə əsl statusu təsdiqləyin.
    """
