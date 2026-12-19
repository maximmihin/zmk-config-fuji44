// Copyright 2025
// https://github.com/manna-harbour/miryoku
//
// Mapping Miryoku для OUMAE Fuji44. Работает на обеих версиях платы:
//  * 38 клавиш: 3x5 букв + 4 тумблера на половинку (нет внешних мизинцевых
//    колонок — их позиции остаются &none и ни на что не влияют);
//  * 44 клавиши: 3x6 букв + 4 тумблера (внешние колонки не используются).
//
// Тумблеры (на каждой половинке 4):
//  * три внутренних — стандартные тумблеры Miryoku (K32–K37),
//    «как на Corne», смещённые к внутреннему краю;
//  * внешний (4-й) — [ / ] (Х / Ъ в русской раскладке ОС) — U_CYR_L/U_CYR_R,
//    определены в custom_config.h. Эта пара клавиш добавлена OUMAE именно
//    под х/ъ, которые не влезают в 3x5.

#if !defined (MIRYOKU_LAYOUTMAPPING_FUJI44)

#define XXX &none

#define MIRYOKU_LAYOUTMAPPING_FUJI44( \
     K00, K01, K02, K03, K04,      K05, K06, K07, K08, K09, \
     K10, K11, K12, K13, K14,      K15, K16, K17, K18, K19, \
     K20, K21, K22, K23, K24,      K25, K26, K27, K28, K29, \
     N30, N31, K32, K33, K34,      K35, K36, K37, N38, N39 \
) \
XXX     K00  K01  K02  K03  K04    K05  K06  K07  K08  K09  XXX \
XXX     K10  K11  K12  K13  K14    K15  K16  K17  K18  K19  XXX \
XXX     K20  K21  K22  K23  K24    K25  K26  K27  K28  K29  XXX \
U_CYR_L K32  K33  K34              K35  K36  K37  U_CYR_R

#endif

#define MIRYOKU_MAPPING MIRYOKU_LAYOUTMAPPING_FUJI44
