# API Clientinin

???+ note

    İstifadəsi göstərilən bütün sorğular sinxrondur. Asinxron versiyalarını istifadə etmək üçün
    bu importu edin və eyni-adlı funksiyaları `await` ilə çağırın:

    ```python
    from integrify.ecustoms import ECustomsAsyncClient
    ```

::: integrify.ecustoms.client.ECustomsClient
    handler: python
    options:
      separate_signature: true

::: integrify.ecustoms.client.ECustomsAsyncClient
    handler: python
    options:
      separate_signature: true

???+ note

    Bunlar artıq hazır yaradılmış klass obyektləridir, birbaşa istifadə üçün nəzərdə tutulub. Əks halda
    bütün sorğuları `ECustomsClientClass().declare()` kimi istifadə etməlisiniz.

::: integrify.ecustoms.client.ECustomsClientClass
    handler: python
    options:
      separate_signature: true
      members:
        - ping
        - declare
        - update_declared
        - declare_commercial
        - declare_azerpost
        - remove_declared
        - get_company_declared
        - get_airwaybill_packages
        - get_customs_operations
        - get_user_declared
        - get_user_deleted
        - approve_search
        - add_to_box
        - cancel_add_to_box
        - depesh
        - cancel_depesh
        - goods_group_list
        - declare_as_user
        - undeclare_as_user
