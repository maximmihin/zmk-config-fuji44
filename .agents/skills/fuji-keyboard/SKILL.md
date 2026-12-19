---
name: Fuji Keyboard (ZMK/Miryoku)
description: OUMAE Fuji сплит-клавиатура (ZMK, Miryoku, RU/EN) — состояние прошивки, рабочий цикл изменений (custom_config.h → push → Actions → прошивка), все известные грабли. Использовать при любых вопросах о клавиатуре пользователя, прошивке ZMK, раскладке Miryoku или репозитории maximmihin/zmk-config-fuji44.
---

# OUMAE Fuji — клавиатура пользователя (ZMK + Miryoku, RU/EN)

Беспроводная сплит-клавиатура **OUMAE Fuji 38 клавиш** (3×5 колонок + 4 тумблера
на половинку; существует 44-клавишная версия 3×6 — репозиторий общий). Прошивка
**ZMK v0.2** на **nice!nano v2**, раскладка **Miryoku** (QWERTY-базовый слой,
ЙЦУКЕН через раскладку ОС). Всё настроено и работает; задача новых сессий —
вносить правки, не собирая заново грабли.

## Текущее состояние

| Что | Значение |
|---|---|
| Репозиторий | `github.com/maximmihin/zmk-config-fuji44` (форк `tsbohc/zmk-config-fuji44`) |
| Локальный клон | `~/Desktop/fuji44-miryoku` (remote `fork` = аккаунт, `origin` = апстрим OUMAE) |
| GitHub CLI | `~/.local/bin/gh`, залогинен `maximmihin`, scopes: repo, **workflow**, gist |
| Сборка | GitHub Actions (`.github/workflows/build.yml` → zmk v0.2), артефакты = .uf2 |
| Bluetooth | ноутбук сопряжён с `F0:5E:48:E2:47:0F` «Fuji44» (trusted, автоподключение), профиль BT 0 |
| Ubuntu | уже настроено: раскладки `us`+`ru`, переключение Super+Space — ничего не менять |
| Mac | НЕ настроено: нужен Russian input source + свап Control⇄Command для Fuji44 (README) |
| Документация | `README.md` (в репо), `~/Desktop/Fuji44_cheatsheet.html` (схема слоёв) |

## Рабочий цикл изменений

1. **Правка**: всё в `miryoku/custom_config.h` (опции Miryoku, свой слой NAV,
   кириллические тумблеры `U_CYR_L/U_CYR_R`). Физическая раскладка —
   `miryoku/mapping/44/fuji44.h`. Слои Miryoku менять не трогая
   (кроме переопределений в custom_config.h).
2. **Локальная проверка** (ловит ошибки макросов до сборки):
   ```bash
   # если /tmp/opencode/zmk нет: git clone -q --depth 1 --branch v0.2 \
   #   --filter=blob:none --sparse https://github.com/zmkfirmware/zmk /tmp/opencode/zmk
   #   && cd /tmp/opencode/zmk && git sparse-checkout set app/dts app/include
   # заглушки zephyr-заголовков: mkdir -p /tmp/opencode/stub/zephyr/dt-bindings/input
   #   && echo '#pragma once' > .../input-event-codes.h && echo '#pragma once' > .../dt-util.h
   cd ~/Desktop/fuji44-miryoku
   gcc -E -P -nostdinc -x assembler-with-cpp \
     -I /tmp/opencode/stub -I /tmp/opencode/zmk/app/dts -I /tmp/opencode/zmk/app/include \
     config/fuji44.keymap -o /tmp/opencode/keymap.pp
   # проверить: grep -c display-name (=23), absence of errors, ожидаемые коды клавиш
   ```
   Коды клавиш в выводе числовые: `0x07<<16|0x14`=Q и т.п.; модификаторы
   `0x01/02/04/08<<24` = LC/LS/LA/LG. Сравнение с референсом — в git-истории.
3. **Шпаргалка**: при изменении раскладки запустить `python3 tools/gen_cheatsheet.py`
   (обновляет `cheatsheet.html` в репо и копию на Desktop) и закоммитить.
4. **Сборка**: `git add -A && git commit && git push fork main` — Actions собирает
   автоматически. Слежение/скачивание:
   ```bash
   GH=~/.local/bin/gh; REPO=maximmihin/zmk-config-fuji44
   RUNID=$($GH run list -R $REPO --limit 1 --json databaseId --jq '.[0].databaseId')
   $GH run watch $RUNID -R $REPO --exit-status
   $GH run download $RUNID -R $REPO -D /tmp/opencode/artifacts
   ```
   Скачивание иногда падает по TLS-таймауту — просто повторить команду.
5. **Прошивка** (см. ниже) — обеих половинок, они независимы.

## Прошивка половинок

- **Левая** (центральная): подключить по USB → зажать **SPACE** (тумблер) и
  нажать **Q** (клавиша BOOT на слое NAV) → бутлоадер → UF2-диск. Отвёртка не нужна.
- **Правая** (периферийная): только **двойное нажатие Reset** под крышкой платы
  («узорный щиток» на корпусе). BOOT-клавиша на периферии НЕ работает (поведение
  исполняется на центральной).
- Заливка: `tools/flash_watcher.sh <файл.uf2>` в фоне — сам дождётся диска,
  смонтирует (автомаунт иногда проспит — есть fallback через udisksctl), скопирует.
- Ошибка `cp` в конце — **нормально** (контроллер перезагружается во время записи).
- Выключатель на каждой половинке: **центр = ВКЛ** (ВЫКЛ рвёт аккумулятор,
  от USB половинка работает даже в ВЫКЛ).
- Файлы: `fuji44_left/right-nice_nano@2.0.0-zmk.uf2`, `settings_reset-*.uf2`
  (аварийный — только если половинки перестали пейриться, СПРОСИТЬ пользователя!).

## Грабли (не наступать повторно)

1. **`miryoku/` лежит в КОРНЕ репозитория**, не в `config/` — include
   `"../miryoku/..."` из `config/fuji44.keymap` резолвится относительно
   каталога кейкапы. Это уже сделано; при копировании не «исправлять».
2. **Живой keymap — корневой `config/fuji44.keymap`**, не
   `config/boards/shields/fuji44/fuji44.keymap` (ZMK ищет в ZMK_CONFIG-корне
   первым; shield-файл в репо удалён).
3. **Пуш, обновляющий workflow-файлы, требует scope `workflow`** у токена gh:
   при ошибке «refusing to allow an OAuth App» сделать
   `gh auth refresh --hostname github.com --scopes workflow` (код вводится на
   github.com/login/device).
4. **USB у ПЕРИФЕРИЙНОЙ (правой) половинки — «пустой»**: lsusb видит
   `1d50:615e` c `config 1 has no interfaces` в dmesg. Это НОРМА (ZMK_USB
   только у центральной). Это НЕ признак «неправильной прошивки» — не гнать
   пользователя перепрошиваться вслепую.
5. **Левая = центральная** (`ZMK_SPLIT_ROLE_CENTRAL` в Kconfig.defconfig для
   fuji44_left), её USB-продукт называется «Fuji44».
6. **Матрица 38-клавишной**: внешние колонки (matrix col 0 слева / col 11 справа)
   физически отсутствуют. Живые позиции: слева cols 1–5, справа cols 6–10,
   тумблеры RC(3,2..5) и RC(3,6..9). Mapping-макрос должен выдавать ровно
   12/12/12/8 токенов (XXX на отсутствующих колонках безвреден).
7. **Половинки можно различить физически**: тумблеры смещены к внутреннему
   краю; спросить у пользователя, если сомневаешься.
8. **Miryoku: свои слои** — определить `MIRYOKU_LAYER_NAV` (и т.п.) в
   `custom_config.h` ДО инклюдов: в `layer_selection.h` стоит проверка
   `#if !defined(...)`. Это отключает альтернативы INVERTEDT/VI/FLIP — учтено.
9. **Макрос отображения получает 40 аргументов** (K00–K09, K10–K19, K20–K29,
   N30,N31,K32–K37,N38,N39). Лишние литералы в теле (U_LNG, U_CYR_*) допустимы
   и попадают во ВСЕ слои.
10. **Behavior-узлы** (mod-morph, tap-dance, macro, hold-tap) в ZMK v0.2
    включаются автоматически по наличию DT-узлов (Kconfig `depends on
    DT_HAS_..._ENABLED`) — ничего дополнительно включать не надо.
11. **Русские буквы, не влезающие в 3×5** (дизайн OUMAE: «лишняя пара клавиш
    под х/ъ»): на внешних тумблерах через hold-tap `u_cyr_l/u_cyr_r`
    (узлы в `config/fuji44.keymap`): левый тап `[`(Х)/hold `]`(Ъ);
    правый тап `;`(Ж)/hold `` ` ``(Ё). RU/EN — `&kp LG(SPACE)` на NAV+T
    (Ubuntu Super+Space, Mac ⌃Space после свапа).
12. **Mac-совместимость без второй прошивки**: буфер обмена на Ctrl
    (`MIRYOKU_CLIPBOARD_WIN`) + на Mac ОДИН раз свапается Control⇄Command
    для этой клавиатуры. Тогда firmware-Ctrl→⌘, firmware-GUI→⌃, LG(SPACE)→⌃Space.
13. **keybr.com**: загрузка своих раскладок — дизайнер на /layouts «work in
    progress», тренироваться на кастомных нельзя. Использовать: EN →
    English (US) + Geometry **Matrix**; RU → {RU} + Emulate. Готовые файлы
    для будущего импорта: `keybr/fuji44_{en,ru}.json` в репо.
14. **Сеть/инструменты в окружении**: DNS работает, github.com доступен напрямую;
    `gh` только в `~/.local/bin` (не в PATH по умолчанию); MCP-картинка
    analyze_image по wayback-URL падает. Старые доки OUMAE — только в
    web.archive.org (сайт переехал на Tilda 16.09.2026).
15. **Artifacts download** иногда падает `TLS handshake timeout` — просто
    повторить. Автомаунт UF2 иногда проспит — watcher сам монтирует.

## Карта файлов репозитория

- `miryoku/custom_config.h` — ГЛАВНЫЙ файл правок (опции, NAV, кириллица)
- `miryoku/mapping/44/fuji44.h` — физический mapping (тумблеры, 38/44 ключей)
- `config/fuji44.keymap` — обёртка + behavior-узлы u_cyr_l/u_cyr_r
- `miryoku/*` (остальное) — апстрим miryoku_zmk, не трогать
- `tools/flash_watcher.sh`, `tools/gen_cheatsheet.py` — скрипты прошивки/шпаргалки
- `cheatsheet.html`, `README.md`, `keybr/*.json` — документация
- `config/boards/shields/fuji44/` — шилд OUMAE (матрица, kscan), не трогать

## Сводка раскладки (для быстрых вопросов)

- Base: QWERTY (ЙЦУКЕН ОС поверх тех же позиций); home-row моды A=GUI S=Alt
  D=Ctrl F=Shift | J=Shift K=Ctrl L=Alt '=GUI (удержание ~200 мс).
- Тумблеры (к центру): `[`(Х)·ESC/MEDIA·SPACE/NAV·TAB/MOUSE |
  RET/SYM·BSPC/NUM·DEL/FUN·`;`(Ж).
- NAV (SPACE+): стрелки/буфер справа, слева моды + BOOT(Q) + RU/EN(T) +
  **Alt+Tab(G)** + **Ctrl+Tab(B)**; реверс — Shift(F/J).
- MEDIA (ESC+): громкость/треки + BT 0–3 (профили устройств) + USB⇄BT.
- Символы/цифры/F: SYM(RET+), NUM(BSPC+), FUN(DEL+); кнопки мыши — BUTTON(Z//).
