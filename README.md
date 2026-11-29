# Gulzor — onlayn gullar do‘koni

**Gulzor** — Urganch shahridagi gullar studiyasi uchun yaratilgan bir faylli (single-file) onlayn do‘kon. Loyiha HTML, CSS va sof JavaScript asosida ishlab chiqilgan bo‘lib, tashqi ma’lumotlar bazasisiz — brauzerning `localStorage` xotirasida ishlaydi.

[![Demo](https://img.shields.io/badge/Demo-GitHub%20Pages-1D3A2E?style=for-the-badge&logo=github)](https://nodira236.github.io/gullar-dokoni/)
[![CI](https://github.com/Nodira236/gullar-dokoni/actions/workflows/ci.yml/badge.svg)](https://github.com/Nodira236/gullar-dokoni/actions/workflows/ci.yml)
[![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)](https://developer.mozilla.org/uz/docs/Web/HTML)
[![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)](https://developer.mozilla.org/uz/docs/Web/CSS)
[![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)](https://developer.mozilla.org/uz/docs/Web/JavaScript)
[![License](https://img.shields.io/badge/License-MIT-C6A15B?style=flat-square)](LICENSE)

**Demo:** https://nodira236.github.io/gullar-dokoni/

![Gulzor bosh sahifasi](docs/img/home.jpg)

## Loyiha haqida

Gulzor — gullar katalogi, buyurtmalar, mijozlar, yetkazib berish va to‘lovlarni boshqarish uchun mo‘ljallangan o‘quv loyihasi. Tizim ikki qismdan iborat: mijoz uchun onlayn vitrina va administrator uchun boshqaruv paneli. Barcha ma’lumotlar brauzerda saqlanadi, shuning uchun loyihani server yoki ma’lumotlar bazasisiz ham to‘liq sinab ko‘rish mumkin.

## Asosiy imkoniyatlar

### Mijoz uchun
- 12 ta buket va kompozitsiyadan iborat katalog
- Kategoriya, munosabat, narx va reyting bo‘yicha filtrlash
- Nom va tarkib bo‘yicha qidiruv
- Buket sahifasida tarkib, o‘lcham, parvarish va yetkazish ma’lumotlari
- Sevimlilar ro‘yxati
- Savat, miqdorni boshqarish va `GULZOR10` promo kodi (10% chegirma)
- 700 000 so‘mdan yuqori buyurtmaga bepul yetkazish
- Onlayn buyurtma: manzil, sana, vaqt va to‘lov usuli
- Buyurtma holatini shaxsiy kabinetda kuzatish
- Payme, Click, bank kartasi va naqd to‘lov

### Administrator uchun
- Login bilan himoyalangan boshqaruv paneli
- Umumiy tushum, buyurtmalar, mijozlar va o‘rtacha chek ko‘rsatkichlari
- 7 kunlik tushum grafigi va buyurtma holatlari diagrammasi
- Buyurtma holatini boshqarish (Yangi → Tasdiqlangan → Tayyorlanmoqda → Yetkazilmoqda → Yetkazilgan)
- Mahsulotlarni qo‘shish, tahrirlash va o‘chirish
- Mijozlar bazasi va xarid tarixi
- Kuryerlarni biriktirish va yetkazishni tasdiqlash
- To‘lovlarni tasdiqlash va qaytarish

### Texnik jihatlar
- Bitta `index.html` fayl — barcha CSS, JavaScript va rasmlar ichida
- Hash-router asosidagi sahifalar (`#/catalog`, `#/cart`, `#/admin` va boshqalar)
- `localStorage` orqali ma’lumotlarni saqlash
- To‘liq moslashuvchan (responsive) dizayn
- Demo ma’lumotlarni bir tugma bilan tiklash

## Demo hisoblar

| Rol | Login | Parol |
|---|---|---|
| Administrator | `admin` | `gulzor2026` |
| Mijoz (demo) | `+998 90 123 45 67` | — |

> Mijoz kabinetiga telefon raqami orqali kiriladi. Yangi raqam kiritilsa, ism ko‘rsatilganda yangi mijoz profili yaratiladi.

## Skrinshotlar

| Katalog | Savat |
|---|---|
| ![Katalog](docs/img/catalog.jpg) | ![Savat](docs/img/cart.jpg) |

| Buyurtma | Buyurtma qabul qilindi |
|---|---|
| ![Buyurtma](docs/img/checkout.jpg) | ![Muvaffaqiyat](docs/img/success.jpg) |

| Administrator paneli | Buyurtmalar |
|---|---|
| ![Admin](docs/img/admin-dashboard.jpg) | ![Buyurtmalar](docs/img/admin-orders.jpg) |

| Mahsulotlar | Yetkazib berish |
|---|---|
| ![Mahsulotlar](docs/img/admin-products.jpg) | ![Yetkazib berish](docs/img/admin-delivery.jpg) |

| Mobil ko‘rinish | Mobil katalog |
|---|---|
| ![Mobil](docs/img/mobile-home.jpg) | ![Mobil katalog](docs/img/mobile-catalog.jpg) |

## Texnologiyalar

- **HTML5** — semantik markup, meta ma’lumotlar, SVG ikonkalar
- **CSS3** — CSS Variables, Grid, Flexbox, animatsiyalar, media queries
- **JavaScript (ES6+)** — SPA router, event delegation, `localStorage`, `Intl` uslubidagi sana formatlash
- **Google Fonts** — Cormorant Garamond va Manrope
- **GitHub Pages** — demo hosting
- **GitHub Actions** — HTML validatsiyasi (CI)

## Loyihani lokal ishga tushirish

Loyiha tashqi bog‘liqliklarsiz ishlaydi. `index.html` faylini brauzerda ochish kifoya. To‘liq funksionallik uchun oddiy HTTP server tavsiya etiladi:

```bash
git clone https://github.com/Nodira236/gullar-dokoni.git
cd gullar-dokoni
python3 -m http.server 8000
```

So‘ng brauzerda `http://localhost:8000` manzilini oching.

## Loyiha tuzilishi

```
gullar-dokoni/
├── index.html              # Bitta faylli web-ilova
├── README.md
├── LICENSE
├── docs/
│   ├── img/                # Skrinshotlar
│   ├── Gulzor_TZ.docx      # Texnik topshiriq
│   └── labs/               # 7 ta laboratoriya ishi
├── scripts/
│   └── validate.py         # CI uchun HTML tekshiruvi
└── .github/
    └── workflows/
        └── ci.yml          # GitHub Actions
```

## Hujjatlar

- [Texnik topshiriq](docs/Gulzor_TZ.docx)
- Laboratoriya ishlari: `docs/labs/`

## Muallif

**Saburova Nodira Nasrulla qizi**
Urganch davlat universiteti, Kompyuter injiniring fakulteti, KIDT yo‘nalishi, masofaviy 236-guruh.

Fan: Loyihalarni boshqarish
Rahbar: Xusainov Shixnazar

## Litsenziya

Loyiha [MIT litsenziyasi](LICENSE) ostida tarqatiladi. © 2026 Saburova Nodira Nasrulla qizi.
