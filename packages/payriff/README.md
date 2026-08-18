# Integrify Payriff

> [!Caution]
> Bütün sorğular rəsmi dokumentasiyaya uyğun yazılsa da, Integrify qeyri-rəsmi API klient-dir.

<p align="center">
  <a href="https://integrify.mmzeynalli.dev/"><img width="400" src="https://raw.githubusercontent.com/Integrify-SDK/integrify-docs-python/main/docs/az/docs/assets/integrify.png" alt="Integrify"></a>
</p>
<p align="center">
    <em>Integrify API inteqrasiyalarını rahatlaşdıran sorğular kitabaxanasıdır. Bu kitabxana Payriff inteqrasiyası üçün nəzərdə tutulmuşdur.</em>
</p>

---

**Dokumentasiya**: [https://integrify.mmzeynalli.dev/integrations/payriff/about/](https://integrify.mmzeynalli.dev/integrations/payriff/about/)

**Kod**: [https://github.com/integrify-sdk/integrify-python/tree/main/packages/payriff](https://github.com/integrify-sdk/integrify-python/tree/main/packages/payriff)

---

## Rəsmi Dokumentasiya

[docs.payriff.com](https://docs.payriff.com/)

> Rəsmi API-reference domeni kimi göstərilən `beta-docs.payriff.com` bu kitabxananın
> yazıldığı tarixdə DNS resolve olunmurdu. Bu kitabxana `docs.payriff.com`-un
> `/api/v3/*` endpoint-lərinə əsaslanır.

## Əsas özəlliklər

- Kitabxana həm sync, həm də async sorğu dəyişimini dəstəkləyir.
- Kitabaxanadakı bütün sinif və funksiyalar tamamilə dokumentləşdirilib.
- Kitabaxanadakı bütün sinif və funksiyalar tipləndirildiyindən, "type hinting" aktivdir.

## Kitabxananın yüklənməsi

<div class="termy">

```console
pip install integrify-payriff
```

</div>

## İstifadəsi

Bu sorğulardan istifadə etmək üçün `PAYRIFF_SECRET_KEY` mühit dəyişəninə dəyər
verməlisiniz (Payriff dashboard → Applications → Show Secret Key).

Ödəniş səhifəsinin dilini dəyişmək istəyirsinizsə, `PAYRIFF_INTERFACE_LANG`
mühit dəyişəninə dəyər verin. Default olaraq Azərbaycan dili (`AZ`) istifadə olunur.

Ödəniş nəticəsi haqda webhook almaq istəyirsinizsə, `PAYRIFF_CALLBACK_URL`
mühit dəyişəninə dəyər verin (hər sorğuda `callback_url` arqumenti ilə də
override edə bilərsiniz).

Sandbox: hər Payriff hesabı "Development mode"-da başlayır. Sınaq kartı:
`4000 0075 4601 2078`, CVV `893`, bitmə tarixi `04/29`.

### Sorğular listi

| Sorğu metodu             | Məqsəd                                          |         Payriff API          | Callback-ə sorğu atılır |
| :------------------------ | :----------------------------------------------- | :---------------------------: | :---------------------: |
| `create_order`            | Ödəniş (checkout linki yaratmaq)                  |      `POST /api/v3/orders`     |            ✅            |
| `get_order_information`   | Sifariş statusunu/tranzaksiyalarını əldə etmək    | `GET /api/v3/orders/{order_id}`|            ❌            |
| `refund`                  | Tam və ya qismən geri qaytarma                    |      `POST /api/v3/refund`     |            ❌            |

### ⚠️ Webhook-lar imzalanmır

Payriff `callbackUrl`-ə göndərdiyi `POST` sorğusunu **imzalamır** (heç bir
sənədləşdirilmiş signature/HMAC yoxdur). Bu o deməkdir ki, hər kəs sizin
callback endpoint-inizə saxta bir sorğu göndərə bilər.

**Callback body-sini heç vaxt ödənişin sübutu kimi istifadə etməyin.** Onu
yalnız "gedib yoxla" siqnalı kimi işlədin: `order_id`-ni götürün və əsl
statusu `get_order_information()` ilə təsdiqləyin.

### Hələ dəstəklənməyənlər

`PRE_AUTH` / capture (`/api/v3/complete`) və saxlanılmış kartla ödəniş
(`/api/v3/autoPay`) hələ implementasiya olunmayıb — ilkin versiya yalnız
sadə "yarat → yönləndir → yoxla → (lazım olarsa) geri qaytar" axınını əhatə edir.
Töhfə (contribution) məmnuniyyətlə qarşılanır.

> [!Caution]
> Bütün sorğular rəsmi dokumentasiyaya uyğun yazılsa da, Integrify qeyri-rəsmi API klient-dir.
