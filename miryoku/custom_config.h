// Copyright 2021 Manna Harbour
// https://github.com/manna-harbour/miryoku
//
// Настройки Miryoku для OUMAE Fuji44.
// Полный список опций: https://github.com/manna-harbour/miryoku/tree/master/docs/reference

// QWERTY в базовом слое и слое TAP. Русская раскладка ОС (ЙЦУКЕН)
// накладывается на те же физические позиции, поэтому QWERTY — правильный
// выбор для пары RU/EN.
#define MIRYOKU_ALPHAS_QWERTY
#define MIRYOKU_TAP_QWERTY

// Буфер обмена на Ctrl (Ctrl+X/C/V/Z, Ctrl+Shift+Z — redo). На Ubuntu
// работает сразу. На macOS один раз поменяйте местами Control и Command
// для этой клавиатуры (System Settings → Keyboard → Keyboard Shortcuts →
// Modifier Keys) — после этого прошивка ведёт себя как «родная» маковская.
#define MIRYOKU_CLIPBOARD_WIN

// Два самых внутренних тумблера (дополнительные, 4-е на каждой половинке)
// переключают язык ввода ОС: GUI+Space = Super+Space на Ubuntu (стандартный
// «переключить раскладку»), а на macOS после свапа модификаторов — это
// Ctrl+Space (стандартный «следующий источник ввода»).
// Если захочется другое сочетание, меняйте здесь, например:
//   #define U_LNG &kp LC(SPACE)   // Ctrl+Space (мак без свапа)
#define U_LNG &kp LG(SPACE)
