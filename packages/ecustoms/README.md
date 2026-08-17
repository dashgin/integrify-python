# Integrify E-Customs

> [!Caution]
> Bütün sorğular rəsmi dokumentasiyalara uyğun yazılsalar da, Integrify qeyri-rəsmi API klient-dir.

<p align="center">
  <a href="https://integrify.mmzeynalli.dev/"><img width="400" src="https://raw.githubusercontent.com/Integrify-SDK/integrify-docs-python/main/docs/az/docs/assets/integrify.png" alt="Integrify"></a>
</p>
<p align="center">
    <em>Integrify API inteqrasiyalarını rahatlaşdıran sorğular kitabaxanasıdır. Bu kitabxana Dövlət Gömrük Komitəsinin (E-Customs) daşıyıcı şirkətlər üçün nəzərdə tutulmuş inteqrasiyası üçündür.</em>
</p>

---

**Dokumentasiya**: [https://integrify.mmzeynalli.dev/integrations/ecustoms/about/](https://integrify.mmzeynalli.dev/integrations/ecustoms/about/)

**Kod**: [https://github.com/Integrify-SDK/integrify-python/tree/main/packages/ecustoms](https://github.com/Integrify-SDK/integrify-python/tree/main/packages/ecustoms)

---

## Rəsmi Dokumentasiya (Carriers V4)

[Azərbaycanca (TEST)](https://ecarrier-fbusiness.customs.gov.az:7540/docs/index.html)

[Azərbaycanca (PROD)](https://ecarrier-fbusiness.customs.gov.az:7545/docs/index.html)

## Əsas özəlliklər

- Kitabxana həm sync, həm də async sorğu dəyişimini dəstəkləyir.
- Kitabaxanadakı bütün sinif və funksiyalar tamamilə dokumentləşdirilib.
- Kitabaxanadakı bütün sinif və funksiyalar tipləndirildiyindən, "type hinting" aktivdir.
- Sorğuların çoxunun məntiq axını (flowsu) izah edilib.

## Kitabxananın yüklənməsi

<div class="termy">

```console
pip install integrify-ecustoms
```

</div>

## İstifadəsi

Bu sorğulardan istifadə edə bilmək üçün, düzgün "environment variable"-ları quraşdırmalısınız. Daha ətraflı [burdan](https://integrify.mmzeynalli.dev/integrations/ecustoms/env/) oxuya bilərsiniz.

### Sorğular listi

| Sorğu metodu              | Məqsəd                                                 | E-Customs API                                                |
| :------------------------ | :----------------------------------------------------- | :----------------------------------------------------------- |
| `ping`                    | Servisin işlək olmasının yoxlanılması                  | `GET /api/v4/carriers/Ping`                                  |
| `declare`                 | Bağlamaların DGK-da qeydiyyata alınması                | `POST /api/v4/carriers`                                      |
| `update_declared`         | Göndərilmiş bağlamaların məlumatlarının dəyişdirilməsi | `PUT /api/v4/carriers`                                       |
| `declare_commercial`      | Kommersiya məqsədli bağlamaların qeydiyyatı            | `POST /api/v4/carriers/commercial`                           |
| `declare_azerpost`        | Azərpoçt bağlamalarının qeydiyyatı                     | `POST /api/v4/carriers/azerpost`                             |
| `remove_declared`         | Bağlamanın Track ID-yə görə silinməsi                  | `DELETE /api/v4/carriers/{tracking_id}`                      |
| `get_company_declared`    | Şirkətin əlavə etdiyi bağlamaların alınması            | `POST /api/v4/carriers/carriersposts/{offset}/{limit}`       |
| `get_airwaybill_packages` | Aviaqaimə üzrə bağlamaların alınması                   | `POST /api/v4/carriers/airwaybillpackages`                   |
| `get_customs_operations`  | Aviaqaimə üzrə gömrük əməliyyatlarının alınması        | `GET /api/v4/carriers/airwaybilloperations/{airwaybill}`     |
| `get_user_declared`       | Vətəndaşların yazdığı bəyannamələrin alınması          | `POST /api/v4/carriers/declarations/{offset}/{limit}`        |
| `get_user_deleted`        | Vətəndaşların sildiyi bəyannamələrin alınması          | `POST /api/v4/carriers/deleteddeclarations/{offset}/{limit}` |
| `approve_search`          | Alınan bəyannamələrin qəbulunun təsdiqlənməsi          | `POST /api/v4/carriers/approvesearch`                        |
| `add_to_box`              | Malların qutulara yığılmasının təsdiqlənməsi           | `POST /api/v4/carriers/addtoboxes`                           |
| `cancel_add_to_box`       | AddToBox əməliyyatının ləğv edilməsi                   | `POST /api/v4/carriers/canceladdtoboxes`                     |
| `depesh`                  | Azərbaycana göndərilən bağlamaların bildirilməsi       | `POST /api/v4/carriers/depesh`                               |
| `cancel_depesh`           | Depeş əməliyyatının ləğv edilməsi                      | `POST /api/v4/carriers/canceldepesh`                         |
| `goods_group_list`        | Mal qruplarının siyahısı                               | `GET /api/v4/carriers/goodsgroupslist`                       |
| `declare_as_user`         | Bəyannamənin vətəndaş adından yazılması (yalnız test)  | `POST /api/v4/addDeclaration`                                |
| `undeclare_as_user`       | Bəyannamənin vətəndaş adından silinməsi (yalnız test)  | `POST /api/v4/deleteDeclaration/{declaration_no}/{doc_no}`   |

### Sinxron sorğu

```python
from integrify.ecustoms import ECustomsClient

resp = ECustomsClient.declare(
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

print(resp.ok, resp.body.code)
```

### Asinxron sorğu

```python
from integrify.ecustoms import ECustomsAsyncClient

resp = await ECustomsAsyncClient.goods_group_list()
```

### Tipik axın (flow)

1. `declare` (və ya `declare_commercial` / `declare_azerpost`) — bağlamanı DGK-ya bildirmək.
2. `get_user_declared` — vətəndaşın həmin bağlamaya yazdığı bəyannaməni almaq.
3. `approve_search` — alınan bəyannamələrin qəbul edildiyini təsdiqləmək (əks halda
   növbəti sorğularda təkrar qayıdacaq).
4. `add_to_box` — malı qutuya yığmaq (bundan sonra müştəri bəyannaməni silə bilmir).
5. `depesh` — bağlamanın Azərbaycana yola düşdüyünü bildirmək.
6. `get_customs_operations` — aviaqaimə üzrə gömrükdə aparılan əməliyyatları izləmək.

> [!Caution]
> Bütün sorğular rəsmi dokumentasiyalara uyğun yazılsalar da, Integrify qeyri-rəsmi API klient-dir.
