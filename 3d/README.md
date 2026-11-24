# OQBOT-1 boshi

Yig'ilgan o'lcham va tekshiruv natijalari: `tekshiruv.json`. Blender fayli: `oqbot_bosh.blend`.

## Qismlar (`stl/`)

| Fayl | Soni | Printerda joylash | Rang |
|---|---|---|---|
| `01_bosh_old` | 1 | kesim tekisligi pastga, ichki tayanch bilan | oq, plastinalar ko'k |
| `02_bosh_orqa` | 1 | kesim tekisligi pastga | oq |
| `03_doppi_qopqoq` | 1 | ochiq tomoni pastga, tayanch bilan | to'q ko'k, bezaklar tilla |
| `04_koz_oynasi_andoza` | 1 | tashqi yuzi yuqoriga | andoza, pastga qarang |
| `05_quloq_ong`, `06_quloq_chap` | 1 tadan | tashqi yuzi pastga, tayanch bilan | to'q ko'k |
| `07_ekran_tutqich_2ta` | 2 | tekis | farqi yo'q |

`01` uchun eng kamida 220 x 220 mm stol va 150 mm balandlik kerak.

## Ko'z oynasi

Oddiy plastikdan bosilgan oyna ekranni to'sadi. `04` ni fit tekshirish va vakuumda quyish andozasi sifatida ishlating, oynani esa tiniq PETG yoki akrildan quyib, qoraytiring.

## Yig'ish

1. Ekranni blokdagi joyiga orqadan kiriting, `07` tutqichni M3 vint bilan mahkamlang.
2. Ko'z oynasini ichkaridan o'rnating.
3. Karnaylarni quloqqa qo'ying, quloqni boshga ichkaridan 3 ta M3 bilan torting.
4. Old va orqani 8 ta M3 bilan ulang, 4 ta shtift ularni tekislaydi.
5. Do'ppini 6 ta M3 bilan ulang: vint bosh ichidan yuqoriga kiradi, shuning uchun old va orqa to'liq yopilishidan oldin qiling.
6. Bo'yin: 56 mm kabel teshigi, atrofida 4 ta M4.

Ekran o'lchami `oqbot_bosh.py` boshidagi `EKRAN` qiymatida. Ekranni sotib olgach, o'lchang va skriptni qayta ishga tushiring.
