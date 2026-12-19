// Copyright 2021 Manna Harbour
// https://github.com/manna-harbour/miryoku
//
// Настройки Miryoku для OUMAE Fuji44.
// Полный список опций: https://github.com/manna-harbour/miryoku/tree/master/docs/reference

// QWERTY в базовом слое и слое TAP. Русская раскладка ОС (ЙЦУКЕН)
// накладывается на те же физические позиции.
#define MIRYOKU_ALPHAS_QWERTY
#define MIRYOKU_TAP_QWERTY

// Буфер обмена на Ctrl (Ctrl+X/C/V/Z, Ctrl+Shift+Z — redo). На Ubuntu
// работает сразу. На macOS один раз поменяйте местами Control и Command
// для этой клавиатуры (System Settings → Keyboard → Keyboard Shortcuts →
// Modifier Keys) — после этого прошивка ведёт себя как «родная» маковская.
#define MIRYOKU_CLIPBOARD_WIN

// Внешние (4-е) тумблеры — для «не влезающих» в 3x5 букв русского алфавита
// (та самая пара клавиш, которую OUMAE добавлял именно под это):
//   левый:  тап = [ (Х),  удержание = ] (Ъ)
//   правый: тап = ; (Ж!), удержание = ` (Ё)
// В английской раскладке с тумблеров доступны [ ] ; ` — плюс скобки
// продублированы в слое NUM, как в стандартном Miryoku.
#define U_CYR_L &u_cyr_l RBKT LBKT   // тап [ / Х, удержание ] / Ъ
#define U_CYR_R &u_cyr_r GRAVE SEMI  // тап ; / Ж, удержание ` / Ё

// Переключение языка ввода: Super+Space на Ubuntu (стандартное «переключить
// источник ввода»), на macOS после свапа модификаторов — Ctrl+Space.
// Клавиша U_LNG живёт в слое NAV (см. переопределение MIRYOKU_LAYER_NAV ниже).
#define U_LNG &kp LG(SPACE)

// Свой слой NAV: стандартный Miryoku NAV + отдельная клавиша RU/EN на месте T
// (верхний ряд, 5-я клавиша левой руки) + Alt+Tab на G (переключение окон)
// и Ctrl+Tab на B (переключение вкладок; на Mac после свапа — ⌘Tab).
// Удерживай SPACE (тумблер) и нажми G/B; обратное направление — с Shift (F/J).
// NB: это переопределяет альтернативы MIRYOKU_NAV_INVERTEDT/VI/FLIP.
#define MIRYOKU_LAYER_NAV \
U_BOOT,            &u_to_U_TAP,   &u_to_U_EXTRA, &u_to_U_BASE, U_LNG,  U_RDO, U_PST, U_CPY, U_CUT, U_UND, \
&kp LGUI,          &kp LALT,      &kp LCTRL,     &kp LSHFT,    &kp LA(TAB),  &u_caps_word, &kp LEFT, &kp DOWN, &kp UP, &kp RIGHT, \
U_NA,              &kp RALT,      &u_to_U_NUM,   &u_to_U_NAV,  &kp LC(TAB),  &kp INS, &kp HOME, &kp PG_DN, &kp PG_UP, &kp END, \
U_NP,              U_NP,          U_NA,          U_NA,         U_NA,   &kp RET, &kp BSPC, &kp DEL,  U_NP, U_NP
