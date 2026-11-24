# PRINT — skelet print navbati (2026-11-09)

Fayllar tartib raqami bilan: **01 dan boshlab ketma-ket bosing.** Har fayl allaqachon print holatida (tekis tomoni stolda, z=0) — slicer'ga tashlang, aylantirmang.
Fayl nomida: `NN_qism_SONIdona_PETG<to'ldirish>[_TAYANCH]`. `_TAYANCH` bo'lsa tayanch (tree support, faqat stoldan) yoqing.

Jami: **88 xil, 249 dona**, plastik taxminan **7.62 kg** (100 % hisobda 10.28 kg). Filament ro'yxatga kirmaydi.

## Sozlamalar

- PETG, sopla 0.6 (shesternya uchun 0.4 yaxshiroq — avval 0.6 bilan sinab ko'ring), qatlam 0.2, 4 devor.
- **Shesternya va vallar (`PETG100`)** — 100 % to'ldirish. **Qolgani (`PETG40`)** — 40 % gyroid, 4 devor.

## Haqiqiy material: PLA (2026-11-15, foydalanuvchi)
Fayl nomlaridagi `PETG` faqat to'ldirish kodi (100/40) — materiali **PLA** (arzonroq, 1–2 kg dan olinadi). Stol robotiga PLA yetadi: qattiqroq va aniqroq, shesternya uchun PETG'dan ham yaxshi. Farqlar:
- **Issiq:** PLA 55–60 °C da yumshaydi. Servo tanasi yukda 40–50 °C — chegarada, lekin yetadi. Robotni quyoshda/mashinada qoldirmang, servo yonida havo yo'li qolsin.
- **Doimiy yuk (creep):** haftalab bir holatda yuk tursa PLA asta egiladi. Qoida: bo'sh turganda servolarni tok-siz qiling (LeRobot `torque_disabled`), qo'lni ko'tarilgan holda qoldirmang.
- **Mo'rt:** zarbada PLA yoriladi, cho'zilmaydi. Podshipnikni bosib kiritishda PLA yorilishi mumkin: teshikni 0.1–0.2 mm kengroq qiling yoki qismni fen bilan 45–50 °C gacha isitib bosing; bolg'a bilan emas, qisqich/press bilan.
- **Qatlam yo'nalishi:** kuch qatlamlar bo'ylab emas, ko'ndalang tushsin (yelka kronshteyni, tirsak asosi). Z bo'yicha PLA eng kuchsiz.
- **Sozlama (PLA, 0.6 sopla):** 210–215 °C, stol 55–60 °C, qatlam 0.2, 4 devor, 5 tepa/past, shesternya 100 %, qolgani 40 % gyroid; shesternya uchun tezlik ≤ 80 mm/s va sovutish 60–70 % (tishlar silliq chiqadi); Arachne yoqiq.
- **Kerak bo'lsa keyin:** faqat 08 shoul_base va 18/19 elbow_base ni PETG/PETG-CF da qayta bosish mumkin — shart emas, avval PLA bilan sinaymiz.
- Brim 5 mm hamma kichik qismlarga (shesternyalar uchib ketmasin). Tayanch faqat `_TAYANCH` belgilangan fayllarga.
- Podshipnik o'rni tor chiqsa: slicer'da XY kompensatsiya −0.1 mm, yoki egov. Avval **A guruhdan 1 to'plam** bosib, 6708/6704/MR63 podshipnik va STS3215 servo bilan yig'ib ko'ring, keyin qolgan 10 to'plam.

## A. Reduktor 3:1 — 11 to'plam (8 qo'l + 3 bel). AVVAL 1 TO'PLAM bosib yig'ib ko'ring

| № | Fayl | Soni | Material | O'lcham, mm | ~g/dona | Tayanch |
|---|---|---|---|---|---|---|
| 01 | `01_ring_gear_11dona_PETG100.stl` | 11 | PETG 100% | 60.0×60.0×10.0 | 13 | — |
| 02 | `02_ring_gear_2_11dona_PETG100.stl` | 11 | PETG 100% | 60.0×60.0×14.0 | 15 | — |
| 03 | `03_satellite_base_11dona_PETG40.stl` | 11 | PETG 40% 4 devor | 41.9×42.0×4.0 | 1 | — |
| 04 | `04_satellite_top_11dona_PETG40.stl` | 11 | PETG 40% 4 devor | 42.0×41.9×11.0 | 6 | — |
| 05 | `05_Spur_Gear_12_teeth_44dona_PETG100.stl` | 44 | PETG 100% | 13.9×13.9×10.0 | 1 | — |
| 06 | `06_Spur_Gear_24_teeth_11dona_PETG100.stl` | 11 | PETG 100% | 27.0×26.9×21.0 | 9 | — |
| 07 | `07_generic_base_sts3215_11dona_PETG40_TAYANCH.stl` | 11 | PETG 40% 4 devor | 50.0×65.0×30.0 | 33 | HA |

## B. Yelka (ikki qo'l)

| № | Fayl | Soni | Material | O'lcham, mm | ~g/dona | Tayanch |
|---|---|---|---|---|---|---|
| 08 | `08_shoul_base_v4_2dona_PETG40_TAYANCH.stl` | 2 | PETG 40% 4 devor | 110.0×110.0×101.4 | 257 | HA |
| 09 | `09_shoul_servo_mount_2dona_PETG40_TAYANCH.stl` | 2 | PETG 40% 4 devor | 69.5×75.0×115.0 | 71 | HA |
| 10 | `10_shoul_servo_mount_cap_2dona_PETG40.stl` | 2 | PETG 40% 4 devor | 69.5×31.7×5.0 | 7 | — |
| 11 | `11_shoul_bearing_shaft_2dona_PETG100.stl` | 2 | PETG 100% | 80.0×80.0×18.0 | 81 | — |
| 12 | `12_shoul_back_bearing_holder_2dona_PETG40.stl` | 2 | PETG 40% 4 devor | 43.0×43.0×16.0 | 10 | — |
| 13 | `13_shoul_to_upper_arm_v2_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 65.2×142.1×44.0 | 60 | — |
| 14 | `14_shoul_to_upper_arm_v2_Mirror_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 63.8×141.9×44.0 | 60 | — |
| 15 | `15_should_to_upper_arm_back_v2_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 63.8×142.3×56.0 | 48 | — |
| 16 | `16_should_to_upper_arm_back_v2_Mirror_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 63.8×141.9×56.0 | 48 | — |

## C. Yuqori qo'l va tirsak

| № | Fayl | Soni | Material | O'lcham, mm | ~g/dona | Tayanch |
|---|---|---|---|---|---|---|
| 17 | `17_Upper_arm_output_shaft_2dona_PETG100_TAYANCH.stl` | 2 | PETG 100% | 70.0×52.0×35.0 | 51 | HA |
| 18 | `18_elbow_base_v3_1dona_PETG40_TAYANCH.stl` | 1 | PETG 40% 4 devor | 71.4×113.8×48.0 | 93 | HA |
| 19 | `19_elbow_base_v3_Mirror_1dona_PETG40_TAYANCH.stl` | 1 | PETG 40% 4 devor | 70.0×113.0×48.0 | 93 | HA |
| 20 | `20_secondary_bearing_holder_2dona_PETG40.stl` | 2 | PETG 40% 4 devor | 32.0×32.0×12.0 | 4 | — |
| 21 | `21_elbow_2_forearm_1_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 98.5×94.5×16.4 | 27 | — |
| 22 | `22_elbow_2_forearm_1_Mirror_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 61.5×100.7×16.4 | 27 | — |
| 23 | `23_elbow_2_forearm_2_1dona_PETG40_TAYANCH.stl` | 1 | PETG 40% 4 devor | 99.3×97.1×24.4 | 21 | HA |
| 24 | `24_elbow_2_forearm_2_Mirror_1dona_PETG40_TAYANCH.stl` | 1 | PETG 40% 4 devor | 62.6×101.8×24.4 | 21 | HA |

## D. Bilak

| № | Fayl | Soni | Material | O'lcham, mm | ~g/dona | Tayanch |
|---|---|---|---|---|---|---|
| 25 | `25_generic_base_sts3215_v3_2dona_PETG40_TAYANCH.stl` | 2 | PETG 40% 4 devor | 57.2×43.1×68.5 | 37 | HA |
| 26 | `26_forearm_yaw_shaft_2dona_PETG100.stl` | 2 | PETG 100% | 43.0×42.9×11.4 | 15 | — |
| 27 | `27_forearm_pitch_mount_v3_1dona_PETG40_TAYANCH.stl` | 1 | PETG 40% 4 devor | 89.7×62.9×41.3 | 33 | HA |
| 28 | `28_forearm_pitch_mount_v3_Mirror_1dona_PETG40_TAYANCH.stl` | 1 | PETG 40% 4 devor | 66.0×66.0×41.3 | 33 | HA |
| 29 | `29_forearm_pitch_input_shaft_2dona_PETG100.stl` | 2 | PETG 100% | 67.7×49.6×10.8 | 12 | — |
| 30 | `30_forearm_pitch_input_shaft_back_2dona_PETG100.stl` | 2 | PETG 100% | 33.0×33.0×6.8 | 5 | — |
| 31 | `31_forearm_pitch_output_shaft_2dona_PETG100.stl` | 2 | PETG 100% | 67.7×49.6×20.0 | 22 | — |
| 32 | `32_forearm_roll_mount_v2_1dona_PETG40_TAYANCH.stl` | 1 | PETG 40% 4 devor | 54.4×63.3×35.6 | 27 | HA |
| 33 | `33_forearm_roll_mount_v2_Mirror_1dona_PETG40_TAYANCH.stl` | 1 | PETG 40% 4 devor | 54.0×62.9×35.4 | 27 | HA |
| 34 | `34_wrist_bearing_mount_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 66.5×72.7×67.5 | 19 | — |
| 35 | `35_wrist_bearing_mount_Mirror_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 66.0×72.0×67.5 | 19 | — |

## E. Bel (3 o'q)

| № | Fayl | Soni | Material | O'lcham, mm | ~g/dona | Tayanch |
|---|---|---|---|---|---|---|
| 36 | `36_torso_base_mount_1dona_PETG40_TAYANCH.stl` | 1 | PETG 40% 4 devor | 126.0×126.0×91.6 | 229 | HA |
| 37 | `37_torso_base_bearing_mount_1dona_PETG40_TAYANCH.stl` | 1 | PETG 40% 4 devor | 126.0×126.0×25.0 | 77 | HA |
| 38 | `38_torso_base_bearing_shaft_1dona_PETG100.stl` | 1 | PETG 100% | 97.9×98.0×17.5 | 106 | — |
| 39 | `39_torso_bearing_inner_shaft_1dona_PETG100_TAYANCH.stl` | 1 | PETG 100% | 112.0×70.0×39.0 | 203 | HA |
| 40 | `40_torso_bearing_cap_4dona_PETG40.stl` | 4 | PETG 40% 4 devor | 43.0×42.9×16.5 | 10 | — |
| 41 | `41_torso_front_bearing_holder_2dona_PETG40.stl` | 2 | PETG 40% 4 devor | 90.0×185.0×52.0 | 155 | — |
| 42 | `42_torso_hinge_arm_1dona_PETG40_TAYANCH.stl` | 1 | PETG 40% 4 devor | 150.0×90.0×80.0 | 168 | HA |
| 43 | `43_torso_hinge_arm_Mirror_1dona_PETG40_TAYANCH.stl` | 1 | PETG 40% 4 devor | 150.0×90.0×80.0 | 168 | HA |
| 44 | `44_torso_servo_arm_2dona_PETG40.stl` | 2 | PETG 40% 4 devor | 43.0×76.5×14.0 | 17 | — |

## F. Bo'yin va bosh asosi (kamera plitasi bosh uchun platforma)

| № | Fayl | Soni | Material | O'lcham, mm | ~g/dona | Tayanch |
|---|---|---|---|---|---|---|
| 45 | `45_generic_base_sts3215_v2_1dona_PETG40_TAYANCH.stl` | 1 | PETG 40% 4 devor | 80.0×60.0×37.4 | 89 | HA |
| 46 | `46_generic_base_sts3215_1dona_PETG40_TAYANCH.stl` | 1 | PETG 40% 4 devor | 46.0×62.9×35.4 | 17 | HA |
| 47 | `47_head_pitch_mount_1dona_PETG40_TAYANCH.stl` | 1 | PETG 40% 4 devor | 63.0×63.0×41.3 | 32 | HA |
| 48 | `48_heal_roll_shaft_1dona_PETG100.stl` | 1 | PETG 100% | 80.0×33.0×11.0 | 18 | — |
| 49 | `49_neck_pitch_arm_left_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 131.5×56.5×10.0 | 22 | — |
| 50 | `50_neck_pitch_arm_right_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 131.5×56.5×12.0 | 24 | — |
| 51 | `51_depth_cam_mount_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 85.0×45.0×35.0 | 15 | — |

## G. Panja — 5 barmoqli qo'l kafti, 2 dona: chap + o'ng. Soni bitta panja uchun; `_chap`/`_ong` yozilganlar oyna juft, qolganini 2 baravar bosing

| № | Fayl | Soni | Material | O'lcham, mm | ~g/dona | Tayanch |
|---|---|---|---|---|---|---|
| 52 | `52_panja_wrist_to_hand_chap_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 33.0×64.5×55.0 | 15 | — |
| 52 | `52_panja_wrist_to_hand_ong_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 33.0×64.5×55.0 | 15 | — |
| 53 | `53_panja_palm_chap_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 82.5×110.4×25.0 | 31 | — |
| 53 | `53_panja_palm_ong_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 82.5×110.4×25.0 | 31 | — |
| 54 | `54_panja_thumb_servo_base_v2_chap_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 41.0×61.9×20.9 | 6 | — |
| 54 | `54_panja_thumb_servo_base_v2_ong_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 41.0×61.9×20.9 | 6 | — |
| 55 | `55_panja_thumb_base_chap_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 40.0×19.5×19.5 | 5 | — |
| 55 | `55_panja_thumb_base_ong_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 40.0×19.5×19.5 | 5 | — |
| 56 | `56_panja_thumb_base_bearing_plug_2dona_PETG100.stl` | 2 | PETG 100% | 18.9×19.0×7.5 | 2 | — |
| 57 | `57_panja_thumb_drive_arm_chap_1dona_PETG100.stl` | 1 | PETG 100% | 34.0×14.2×20.7 | 1 | — |
| 57 | `57_panja_thumb_drive_arm_ong_1dona_PETG100.stl` | 1 | PETG 100% | 34.0×14.2×20.7 | 1 | — |
| 58 | `58_panja_finger_mount_8dona_PETG40.stl` | 8 | PETG 40% 4 devor | 11.0×17.9×16.4 | 1 | — |
| 59 | `59_panja_drive_arm_4dona_PETG100.stl` | 4 | PETG 100% | 20.0×34.9×9.3 | 1 | — |
| 60 | `60_panja_drive_arm_long_4dona_PETG100.stl` | 4 | PETG 100% | 20.0×55.6×5.0 | 2 | — |
| 61 | `61_panja_v4_main_drive_link_v8_10dona_PETG100.stl` | 10 | PETG 100% | 14.0×50.0×17.0 | 4 | — |
| 62 | `62_panja_v4_front_drive_link_v3_10dona_PETG100.stl` | 10 | PETG 100% | 8.3×44.8×2.0 | 1 | — |
| 63 | `63_panja_v5_front_link_10dona_PETG100.stl` | 10 | PETG 100% | 12.4×43.8×15.0 | 6 | — |

## H. Statik oyoq qobig'i (yurmaydi): 4040 H-ramka ustiga. Pol z=-826.7, balandlik 1700 mm. Metall: ustun 300, tos 320, oyoq 2x657.2 mm, faner tovon 2x — SOTIB_OLISH.md

| № | Fayl | Soni | Material | O'lcham, mm | ~g/dona | Tayanch |
|---|---|---|---|---|---|---|
| 64 | `64_oyoq_chap_1_old_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 120.0×62.0×202.3 | 135 | — |
| 65 | `65_oyoq_chap_1_orqa_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 120.0×62.0×202.3 | 135 | — |
| 66 | `66_oyoq_chap_2_old_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 132.0×64.0×205.6 | 149 | — |
| 67 | `67_oyoq_chap_2_orqa_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 132.0×64.0×205.6 | 149 | — |
| 68 | `68_oyoq_chap_3_old_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 144.0×66.0×195.6 | 157 | — |
| 69 | `69_oyoq_chap_3_orqa_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 144.0×66.0×195.6 | 157 | — |
| 70 | `70_poyabzal_chap_uchi_1dona_PETG40_TAYANCH.stl` | 1 | PETG 40% 4 devor | 166.7×163.4×70.0 | 129 | HA |
| 71 | `71_poyabzal_chap_tovoni_1dona_PETG40_TAYANCH.stl` | 1 | PETG 40% 4 devor | 166.8×203.4×70.0 | 136 | HA |
| 72 | `72_oyoq_ong_1_old_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 120.0×62.0×202.3 | 135 | — |
| 73 | `73_oyoq_ong_1_orqa_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 120.0×62.0×202.3 | 135 | — |
| 74 | `74_oyoq_ong_2_old_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 132.0×64.0×205.6 | 149 | — |
| 75 | `75_oyoq_ong_2_orqa_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 132.0×64.0×205.6 | 149 | — |
| 76 | `76_oyoq_ong_3_old_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 144.0×66.0×195.6 | 157 | — |
| 77 | `77_oyoq_ong_3_orqa_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 144.0×66.0×195.6 | 157 | — |
| 78 | `78_poyabzal_ong_uchi_1dona_PETG40_TAYANCH.stl` | 1 | PETG 40% 4 devor | 166.7×163.4×70.0 | 129 | HA |
| 79 | `79_poyabzal_ong_tovoni_1dona_PETG40_TAYANCH.stl` | 1 | PETG 40% 4 devor | 166.8×203.4×70.0 | 136 | HA |
| 80 | `80_tos_1_chap_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 168.0×100.0×148.8 | 215 | — |
| 81 | `81_tos_1_ong_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 168.0×100.0×148.8 | 215 | — |
| 82 | `82_tos_2_chap_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 168.0×100.0×138.8 | 199 | — |
| 83 | `83_tos_2_ong_1dona_PETG40.stl` | 1 | PETG 40% 4 devor | 168.0×100.0×138.8 | 199 | — |

## Bosilmaydi (sotib olinadi yoki kerak emas)

- Tana plastinasi (hrc5) ×2 — 4 mm alyumin, DXF: `manufacturing/cad/tana_plastina/tana_plastina_yopiq.dxf`
- 150×20 mm plitalar ×7, yelka podshipnik plitalari ×4 — uglerod/alyumin (yoki PETG-CF 6 mm — hozircha ro'yxatda yo'q)
- Servo, podshipnik, vint, profil, tortqi — `tadqiqot/SOTIB_OLISH.md`
- Panja uchun sotib olinadi (har panjaga): 4 × SCS0009 + 2 × STS3032 servo, podshipnik 6703 ×1, servo gornlari (SCS0009 arm/cross — qirqiladi), silikon barmoq uchlari. Panja Blender skeletiga hali joylanmagan (bilak uchiga `wrist_to_hand` bilan ulanadi).
- Alternativ: oddiy qisqich — xohlasangiz alohida chiqaraman, hozir navbatda yo'q.
- chest_plate_holder_v2 ×2 — yig'ilmada yo'q: o'rnini sharnir qo'li / bosh asosi egallaydi
- ear ×1 — quloq (SCS0009 servo) — bizga kerak emas
- ear_Mirror ×1 — quloq (SCS0009 servo) — bizga kerak emas
- ear_servo_mount ×1 — quloq (SCS0009 servo) — bizga kerak emas
- ear_servo_mount_Mirror ×1 — quloq (SCS0009 servo) — bizga kerak emas

Rasm: `navbat_rasm.png` (hamma qism print holatida). Jismoniy sinov yo'q — birinchi to'plam sinovdan o'tmaguncha ommaviy bosmang.
