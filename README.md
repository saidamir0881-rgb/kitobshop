# KitobShop — test-first mashqi

![CI status](https://github.com/saidamir0881-rgb/kitobshop/actions/workflows/ci.yml/badge.svg?branch=main)

GitHub Actions pipeline: install → test → lint → build. [Runlar tarixi](https://github.com/saidamir0881-rgb/kitobshop/actions/workflows/ci.yml).

KitobShop buyurtmasi uchun kichik chegirma hisoblagichi. Python 3 kerak.

## Ishga tushirish

```bash
python -m unittest -v
```

## Sinov jurnali

| Qadam | Fayl/qator | Kutilgan | Keldi | Natija |
|---|---|---|---|---|
| 1. Chegirma testi yozildi | `test_kitobshop.py`, `test_applies_discount_to_subtotal` | 100 000 so'mdan 15% chegirma = 85 000 | Dastlab `kitobshop` moduli mavjud emasligi sabab import xatosi | Qizil, kutilgan |
| 2. Hisoblagich qo'shildi | `kitobshop.py`, 4–10-qator | Chegirma summasini ayirish | Test 85 000 natija berdi | Yashil |
| 3. Qo'shimcha tekshiruvlar | `test_kitobshop.py`, 10–17-qator | 0% o'zgarmaydi; 100% dan yuqori chegirma rad etiladi | Ikkala test o'tdi | Yashil |

## CI jurnali

| Commit | O'zgarish | Kutilgan | Holat |
|---|---|---|---|
| `11b3614` | Workflow qo'shildi; `kitobshop.py` ichiga ishlatilmagan `unused_marker` o'zgaruvchisi ataylab kiritildi | Install va test o'tadi, lint ishlatilmagan o'zgaruvchi xatosida to'xtaydi, build bajarilmaydi | GitHub Actions natijasini Actions sahifasida tekshiring |
| Keyingi commit | `unused_marker` olib tashlanadi | Install → test → lint → build hammasi o'tadi | Run linki Actions sahifasida ko'rinadi |

Qizil va yashil run natijalari GitHub Actions sahifasida saqlanadi. Yashil run chiqqach, uning aniq linkini yuqoridagi jurnalga qo'shing.

## Copilot so'rovi va qaror

**So'rov:** `kitobshop.py dagi total_with_discount funksiyasini tekshir. Manfiy subtotal va 0–100 oralig'idan tashqaridagi chegirma uchun ValueError chiqarilishini, 15% chegirma 100000 dan 85000 qaytarishini tekshiruvchi minimal unittest testlarini taklif qil. Mavjud testlarni o'zgartirma.`

**Qaror:** Taklifni qisman qabul qildim: chegaraviy holatlar uchun testlarni qo'shdim. Funksiya uchun taklif qilingan tekshiruvlarni ham qo'shib, test bilan mosligini ko'rdim. Taklif qilingan o'zgarishlar Copilot'dan olinmagan; ular ushbu mashq uchun qo'lda yozilgan. GitHub Copilot bilan tekshirishni repo'ni GitHub'ga joylaganingizdan keyin bajarib, uning haqiqiy taklifi/qarorini энэ журналд шинэчилнэ үү.
