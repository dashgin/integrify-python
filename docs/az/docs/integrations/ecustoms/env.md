# Mühit dəyişənləri

## Haqqında

Aşağıdakı cədvəldə bütün mühit dəyişənləri ilə tanış ola bilərsiniz.

| Dəyişənin adı           | Məcburi?                  | Mənası                                                                | Default dəyəri |
| ----------------------- | ------------------------- | --------------------------------------------------------------------- | -------------- |
| `ECUSTOMS_API_KEY`      | :fontawesome-solid-check: | DGK tərəfindən daşıyıcı şirkətə verilən API açarı (`ApiKey` header-i) | `-`            |
| `ECUSTOMS_ENV`          | :fontawesome-solid-xmark: | İstifadə olunan mühit: `test` və ya `prod`                            | `test`         |
| `ECUSTOMS_LANG`         | :x:                       | Cavabların (xəta mesajlarının) dili (`lang` header-i)                 | `az`           |
| `ECUSTOMS_CUSTOMS_CODE` | :x:                       | Gömrük orqanının kodu (yalnız test sorğuları üçün)                    | `-`            |

???+ note
    `ECUSTOMS_ENV` dəyəri `prod` olduqda sorğular
    `https://ecarrier-fbusiness.customs.gov.az:7545` ünvanına, əks halda
    `https://ecarrier-fbusiness.customs.gov.az:7540` (test) ünvanına gedir.

## .env template

```text
ECUSTOMS_API_KEY=
ECUSTOMS_ENV=test
ECUSTOMS_LANG=az
ECUSTOMS_CUSTOMS_CODE=
```
