#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Генератор HTML-шпаргалки для OUMAE Fuji44 (38 клавиш) с раскладкой Miryoku.
Тумблеры: внешний 4-й = [ / ] (Х / Ъ), внутренние 3 = классический Miryoku.
RU/EN — отдельная клавиша в слое NAV (позиция T)."""

E = ('·', '', '', 'empty')  # пустая клавиша

def L(t, s='', h='', c=''):
    return (t, s, h, c)

CYR_L = L('[', 'Х', ']/Ъ', 'cyr')
CYR_R = L(';', 'Ж', '`/Ё', 'cyr')

BASE_LEFT = [
    [L('Q','Й'), L('W','Ц'), L('E','У'), L('R','К'), L('T','Е')],
    [L('A','Ф','GUI','mod'), L('S','Ы','Alt','mod'), L('D','В','Ctrl','mod'), L('F','А','Shift','mod'), L('G','П')],
    [L('Z','Я','BUTTON','lhold'), L('X','Ч'), L('C','С'), L('V','М'), L('B','И')],
]
BASE_RIGHT = [
    [L('Y','Н'), L('U','Г'), L('I','Ш'), L('O','Щ'), L('P','З')],
    [L('H','Р'), L('J','О','Shift','mod'), L('K','Л','Ctrl','mod'), L('L','Д','Alt','mod'), L("'", 'Э', 'GUI', 'mod')],
    [L('N','Т'), L('M','Ь'), L(',','Б'), L('.','Ю'), L('/','.','BUTTON','lhold')],
]
BASE_LTHUMBS = [CYR_L, L('ESC','tap','MEDIA','thumb-l'), L('SPACE','tap','NAV','thumb-l'), L('TAB','tap','MOUSE','thumb-l')]
BASE_RTHUMBS = [L('ENTER','tap','SYM','thumb-l'), L('BSPC','tap','NUM','thumb-l'), L('DEL','tap','FUN','thumb-l'), CYR_R]

def clip(t, chord):
    return L(t, chord, '', 'clip')

NAV = dict(
    id='nav', title='NAV — навигация, буфер обмена и RU/EN',
    how='Удерживай <b>SPACE</b> (тумблер). Правая рука — стрелки, левая — модификаторы.<br><b>Смена языка RU/EN</b>: держи SPACE и нажми <b style="color:#9a3412">T</b>. <b>Alt+Tab</b> (окна) — <b>G</b>; <b>Ctrl+Tab</b> (вкладки) — <b>B</b>; с Shift (F/J) — в обратную сторону.',
    left=[
        [L('BOOT','бутлоадер','','boot'), L('→TAP','закрепить','','to'), L('→EXTRA','закрепить','','to'), L('→BASE','вернуться','','to'), L('RU/EN','язык','','lng')],
        [L('GUI','','','mod'), L('Alt','','','mod'), L('Ctrl','','','mod'), L('Shift','','','mod'), L('⇄','Alt+Tab · окна','','nav')],
        [E, L('RAlt','','','mod'), L('→NUM','закрепить','','to'), L('→NAV','закрепить','','to'), L('⇥','Ctrl+Tab · вкладки','','nav')],
    ],
    lthumbs=[CYR_L, E, E, E],
    right=[
        [clip('REDO','Ctrl+Y'), clip('PASTE','Ctrl+V'), clip('COPY','Ctrl+C'), clip('CUT','Ctrl+X'), clip('UNDO','Ctrl+Z')],
        [L('CAPS⎵','caps word','','nav'), L('←','','','nav'), L('↓','','','nav'), L('↑','','','nav'), L('→','','','nav')],
        [L('INS','','','nav'), L('HOME','','','nav'), L('PGDN','','','nav'), L('PGUP','','','nav'), L('END','','','nav')],
    ],
    rthumbs=[L('ENTER'), L('BSPC'), L('DEL'), CYR_R],
)

NUM = dict(
    id='num', title='NUM — цифры',
    how='Удерживай <b>BSPC</b> (правый тумблер, второй от центра). Цифры — левой рукой, как на нумпаде.',
    left=[
        [L('['), L('7'), L('8'), L('9'), L(']')],
        [L(';'), L('4'), L('5'), L('6'), L('=')],
        [L('`'), L('1'), L('2'), L('3'), L('\\')],
    ],
    lthumbs=[CYR_L, L('.'), L('0'), L('-')],
    right=[
        [E, L('→BASE','вернуться','','to'), L('→EXTRA','закрепить','','to'), L('→TAP','закрепить','','to'), L('BOOT','бутлоадер','','boot')],
        [E, L('Shift','','','mod'), L('Ctrl','','','mod'), L('Alt','','','mod'), L('GUI','','','mod')],
        [E, L('→NUM','закрепить','','to'), L('→NAV','закрепить','','to'), L('RAlt','','','mod'), E],
    ],
    rthumbs=[E, E, E, CYR_R],
)

SYM = dict(
    id='sym', title='SYM — символы',
    how='Удерживай <b>ENTER</b> (внутренний правый тумблер). Символы — левой рукой.',
    left=[
        [L('{'), L('&'), L('*'), L('('), L('}')],
        [L(':'), L('$'), L('%'), L('^'), L('+')],
        [L('~'), L('!'), L('@'), L('#'), L('|')],
    ],
    lthumbs=[CYR_L, L('('), L(')'), L('_')],
    right=[
        [E, L('→BASE','вернуться','','to'), L('→EXTRA','закрепить','','to'), L('→TAP','закрепить','','to'), L('BOOT','бутлоадер','','boot')],
        [E, L('Shift','','','mod'), L('Ctrl','','','mod'), L('Alt','','','mod'), L('GUI','','','mod')],
        [E, L('→SYM','закрепить','','to'), L('→MOUSE','закрепить','','to'), L('RAlt','','','mod'), E],
    ],
    rthumbs=[E, E, E, CYR_R],
)

FUN = dict(
    id='fun', title='FUN — F-клавиши',
    how='Удерживай <b>DEL</b> (правый внешний тумблер... точнее — тумблер DEL, второй с края). F-клавиши — левой рукой (как нумпад: F1–F3 внизу).',
    left=[
        [L('F12'), L('F7'), L('F8'), L('F9'), L('PSCRN','PrintScr')],
        [L('F11'), L('F4'), L('F5'), L('F6'), L('SLCK','ScrollLk')],
        [L('F10'), L('F1'), L('F2'), L('F3'), L('PAUSE')],
    ],
    lthumbs=[CYR_L, L('MENU','App-клавиша'), L('SPACE'), L('TAB')],
    right=[
        [E, L('→BASE','вернуться','','to'), L('→EXTRA','закрепить','','to'), L('→TAP','закрепить','','to'), L('BOOT','бутлоадер','','boot')],
        [E, L('Shift','','','mod'), L('Ctrl','','','mod'), L('Alt','','','mod'), L('GUI','','','mod')],
        [E, L('→FUN','закрепить','','to'), L('→MEDIA','закрепить','','to'), L('RAlt','','','mod'), E],
    ],
    rthumbs=[E, E, E, CYR_R],
)

MEDIA = dict(
    id='media', title='MEDIA — медиа, Bluetooth и профили',
    how='Удерживай <b>ESC</b> (внешний левый тумблер, вторая клавиша). Управление — правой рукой.',
    left=[
        [L('BOOT','бутлоадер','','boot'), L('→TAP','закрепить','','to'), L('→EXTRA','закрепить','','to'), L('→BASE','вернуться','','to'), E],
        [L('GUI','','','mod'), L('Alt','','','mod'), L('Ctrl','','','mod'), L('Shift','','','mod'), E],
        [E, L('RAlt','','','mod'), L('→FUN','закрепить','','to'), L('→MEDIA','закрепить','','to'), E],
    ],
    lthumbs=[CYR_L, E, E, E],
    right=[
        [L('RGB⏻','вкл/выкл RGB','','media'), L('RGB FX','эффект','','media'), L('RGB H+','цвет','','media'), L('RGB S+','насыщ.','','media'), L('RGB B+','яркость','','media')],
        [L('PWR','питание доп.','','media'), L('⏮','прош. трек','','media'), L('🔉','тише','','media'), L('🔊','громче','','media'), L('⏭','след. трек','','media')],
        [L('USB⇄BT','вывод','','bt'), L('BT 0','профиль','','bt'), L('BT 1','профиль','','bt'), L('BT 2','профиль','','bt'), L('BT 3','профиль','','bt')],
    ],
    rthumbs=[L('⏹','стоп','','media'), L('▶⏸','play/pause','','media'), L('🔇','mute','','media'), CYR_R],
)

MOUSE = dict(
    id='mouse', title='MOUSE — мышь (выключен по умолчанию)',
    how='Удерживай <b>TAB</b> (внутренний левый тумблер). Слой не активен, пока не добавишь <code>CONFIG_ZMK_POINTING=y</code> в <code>config/fuji44.conf</code>.',
    left=NAV['left'],
    lthumbs=[CYR_L, E, E, E],
    right=[
        [clip('REDO','Ctrl+Y'), clip('PASTE','Ctrl+V'), clip('COPY','Ctrl+C'), clip('CUT','Ctrl+X'), clip('UNDO','Ctrl+Z')],
        [E, L('⇖','мышь ←←','','mouse'), L('⇙','мышь ↓↓','','mouse'), L('⇗','мышь ↑↑','','mouse'), L('⇘','мышь →→','','mouse')],
        [E, L('←←','скролл','','scroll'), L('↓↓','скролл','','scroll'), L('↑↑','скролл','','scroll'), L('→→','скролл','','scroll')],
    ],
    rthumbs=[L('ПКМ','','','mouse'), L('ЛКМ','','','mouse'), L('СКМ','','','mouse'), CYR_R],
)

BUTTON = dict(
    id='button', title='BUTTON — кнопки мыши и буфер',
    how='Удерживай <b>Z</b> или <b>/</b> (крайние клавиши нижнего ряда).',
    left=[
        [clip('UNDO','Ctrl+Z'), clip('CUT','Ctrl+X'), clip('COPY','Ctrl+C'), clip('PASTE','Ctrl+V'), clip('REDO','Ctrl+Y')],
        [L('GUI','','','mod'), L('Alt','','','mod'), L('Ctrl','','','mod'), L('Shift','','','mod'), E],
        [clip('UNDO','Ctrl+Z'), clip('CUT','Ctrl+X'), clip('COPY','Ctrl+C'), clip('PASTE','Ctrl+V'), clip('REDO','Ctrl+Y')],
    ],
    lthumbs=[CYR_L, L('СКМ','','','mouse'), L('ЛКМ','','','mouse'), L('ПКМ','','','mouse')],
    right=[
        [clip('REDO','Ctrl+Y'), clip('PASTE','Ctrl+V'), clip('COPY','Ctrl+C'), clip('CUT','Ctrl+X'), clip('UNDO','Ctrl+Z')],
        [E, L('Shift','','','mod'), L('Ctrl','','','mod'), L('Alt','','','mod'), L('GUI','','','mod')],
        [clip('REDO','Ctrl+Y'), clip('PASTE','Ctrl+V'), clip('COPY','Ctrl+C'), clip('CUT','Ctrl+X'), clip('UNDO','Ctrl+Z')],
    ],
    rthumbs=[L('ПКМ','','','mouse'), L('ЛКМ','','','mouse'), L('СКМ','','','mouse'), CYR_R],
)

TAP = dict(
    id='tap', title='TAP — запасной «буквенный» слой',
    how='Обычно не нужен: сюда попадают через закрепление <b>→TAP</b>. То же QWERTY, но тумблеры без удержаний.',
    left=BASE_LEFT, right=BASE_RIGHT,
    lthumbs=[CYR_L, L('ESC'), L('SPACE'), L('TAB')],
    rthumbs=[L('ENTER'), L('BSPC'), L('DEL'), CYR_R],
)

def key_html(t, s='', h='', c=''):
    cls = 'k' + (' ' + c if c else '')
    inner = f'<span class="t">{t}</span>'
    if s:
        inner += f'<span class="s">{s}</span>'
    if h:
        inner += f'<span class="h">⎋ {h}</span>'
    return f'<div class="{cls}">{inner}</div>'

def hand_html(rows, thumbs):
    out = ['<div class="hand">']
    for row in rows:
        out.append('<div class="row">')
        out.extend(key_html(*k) for k in row)
        out.append('</div>')
    out.append('<div class="thumbs">')
    out.extend(key_html(*k) for k in thumbs)
    out.append('</div></div>')
    return ''.join(out)

def board_html(layer):
    return (f'<div class="board" id="{layer["id"]}">'
            f'<div class="how">{layer["how"]}</div>'
            f'<div class="hands"><div class="handwrap">{hand_html(layer["left"], layer["lthumbs"])}<div class="handlabel">левая</div></div>'
            f'<div class="mid"></div>'
            f'<div class="handwrap">{hand_html(layer["right"], layer["rthumbs"])}<div class="handlabel">правая</div></div></div></div>')

CSS = '''
:root { --key: #e9e9ee; --txt: #1d1d22; --sub: #8a8a95; }
* { box-sizing: border-box; }
body { font-family: -apple-system, 'Segoe UI', Ubuntu, sans-serif; background: #f2f2f5; color: var(--txt); margin: 0; padding: 24px; }
.wrap { max-width: 1060px; margin: 0 auto; }
h1 { font-size: 26px; margin: 0 0 4px; }
h2 { font-size: 18px; margin: 34px 0 6px; padding-bottom: 6px; border-bottom: 2px solid #d8d8e0; }
.sub { color: #666; margin: 0 0 18px; }
.rules { background: #fff; border: 1px solid #ddd; border-radius: 12px; padding: 14px 18px; margin-bottom: 8px; }
.rules b { color: #b45309; }
.legend { background: #fff; border: 1px solid #ddd; border-radius: 12px; padding: 12px 18px; margin-bottom: 20px; font-size: 13px; display: flex; flex-wrap: wrap; gap: 10px 18px; }
.legend span { display: inline-flex; align-items: center; gap: 6px; }
.chip { width: 16px; height: 16px; border-radius: 4px; display: inline-block; border: 1px solid #bbb; }
.board { background: #fff; border: 1px solid #ddd; border-radius: 14px; padding: 14px 16px 8px; margin-bottom: 6px; }
.how { font-size: 13.5px; color: #555; margin: 0 0 12px; }
.hands { display: flex; align-items: flex-start; justify-content: center; }
.handwrap { text-align: center; }
.handlabel { font-size: 11px; color: #999; margin-top: 4px; letter-spacing: 1px; text-transform: uppercase; }
.mid { width: 28px; }
.row { display: grid; grid-template-columns: repeat(5, 1fr); gap: 5px; margin-bottom: 5px; }
.thumbs { display: grid; grid-template-columns: repeat(4, 1fr); gap: 5px; margin-top: 8px; padding-left: 20%; }
.k { background: var(--key); border-radius: 8px; height: 58px; display: flex; flex-direction: column; align-items: center; justify-content: center; border-bottom: 3px solid #c9c9d2; position: relative; }
.thumbs .k { height: 52px; }
.k .t { font-size: 15px; font-weight: 600; }
.k .s { font-size: 10.5px; color: var(--sub); margin-top: 1px; }
.k .h { font-size: 10px; color: #475569; margin-top: 2px; background: #eef2f7; border-radius: 4px; padding: 0 4px; }
.k.mod { background: #dbeafe; border-bottom-color: #93c5fd; }
.k.lhold { background: #fef3c7; border-bottom-color: #fcd34d; }
.k.clip { background: #dcfce7; border-bottom-color: #86efac; }
.k.nav { background: #ede9fe; border-bottom-color: #c4b5fd; }
.k.media { background: #ccfbf1; border-bottom-color: #5eead4; }
.k.bt { background: #cffafe; border-bottom-color: #67e8f9; }
.k.boot { background: #fee2e2; border-bottom-color: #fca5a5; }
.k.lng { background: #ffedd5; border-bottom-color: #fdba74; }
.k.cyr { background: #fde68a; border-bottom-color: #f59e0b; }
.k.thumb-l { background: #fef9c3; border-bottom-color: #fde047; }
.k.mouse { background: #fdf4ff; border-bottom-color: #f0abfc; }
.k.scroll { background: #faf5ff; border-bottom-color: #d8b4fe; }
.k.to { background: #f1f5f9; border-bottom-color: #cbd5e1; }
.k.empty { background: #ececf1; border-bottom-color: #d9d9e1; opacity: .45; }
.k.empty .t { color: #aaa; font-weight: 400; }
.k.lng .t { color: #9a3412; }
.k.cyr .t { color: #92400e; }
.note { font-size: 12.5px; color: #666; margin: 6px 0 0; }
footer { margin-top: 26px; font-size: 12.5px; color: #777; line-height: 1.6; }
kbd { background: #fff; border: 1px solid #ccc; border-bottom-width: 2px; border-radius: 4px; padding: 1px 5px; font-size: 11.5px; }
code { background: #eef; border-radius: 4px; padding: 0 4px; font-size: 12px; }
@media print { body { padding: 8px; } .board { break-inside: avoid; } }
'''

HTML_HEAD = f'''<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Fuji44 · Miryoku — шпаргалка</title>
<style>{CSS}</style></head>
<body><div class="wrap">
<h1>Fuji44 · Miryoku <span style="font-weight:400;font-size:16px;color:#888">(38 клавиш)</span></h1>
<p class="sub">QWERTY + ЙЦУКЕН · русско-английская · Mac &amp; Ubuntu</p>
<div class="rules">
<b>Как читать:</b> крупная надпись — что делает <b>тап</b>; мелкая внизу с ⎋ — что даёт <b>удержание ~0,2 с</b>.
Русские буквы на базовом слое — те же позиции, что латинские.
<b>Смена языка RU/EN</b> — в слое NAV: держи <b>SPACE</b> и нажми <b style="color:#9a3412">T</b>.
Внешние тумблеры — русские буквы, которых нет на 3×5: левый тап = <b>[</b> (Х), удержание = <b>]</b> (Ъ);
правый тап = <b>;</b> (Ж), удержание = <b>`</b> (Ё).
Модификаторы на домашнем ряду: зажми клавишу буквы и держи.
</div>
<div class="legend">
<span><i class="chip" style="background:#dbeafe"></i>модификатор (удержание)</span>
<span><i class="chip" style="background:#dcfce7"></i>буфер обмена</span>
<span><i class="chip" style="background:#ede9fe"></i>навигация</span>
<span><i class="chip" style="background:#fef9c3"></i>тумблер: тап/удержание слоя</span>
<span><i class="chip" style="background:#fde68a"></i>[ / ] = Х / Ъ</span>
<span><i class="chip" style="background:#ffedd5"></i>RU/EN</span>
<span><i class="chip" style="background:#ccfbf1"></i>медиа</span>
<span><i class="chip" style="background:#cffafe"></i>Bluetooth</span>
<span><i class="chip" style="background:#fee2e2"></i>BOOT (бутлоадер)</span>
<span><i class="chip" style="background:#f1f5f9"></i>закрепить слой</span>
</div>
'''

HTML_FOOT = '''
<footer>
<p><b>Тумблеры</b> (по 4 на половинку, к центру →): <b>[</b>·ESC·SPACE·TAB | RET·BSPC·DEL·<b>;</b>.
Внутренние три — классические тумблеры Miryoku (как на Corne). Внешние — русские буквы, которых
нет в 3×5: левый тап <b>[</b>=Х, удержание <b>]</b>=Ъ; правый тап <b>;</b>=Ж, удержание <b>`</b>=Ё.
В английской раскладке это [ ] ; ` (скобки также есть в слое NUM).
RU/EN: держи SPACE (тумблер) и нажми T — Super+Space на Ubuntu, на Mac (после свапа модификаторов) — Ctrl+Space.</p>
<p><b>Про Mac:</b> один раз поменяй местами модификаторы для этой клавиатуры (System Settings → Keyboard → Modifier Keys: Control⇄Command).
После этого Ctrl-шорткаты прошивки работают как ⌘, RU/EN переключает язык через ⌃Space, а «GUI» на домашнем ряду — это ⌃.
На Ubuntu ничего настраивать не нужно: Super+Space и раскладки us+ru уже стоят.</p>
<p>BOOT на NAV/MEDIA — перезагрузка <b>левой</b> половинки в бутлоадер (удобно для прошивки: подключи левую по USB, держи SPACE и нажми Q);
правую — только двойным нажатием Reset под крышкой.</p>
<p><b>BT-профили</b> (слой MEDIA): тап по <b>BT 0…3</b> — выбрать профиль (начать сопряжение, если он пустой); с зажатым Shift — сбросить профиль. <b>USB⇄BT</b> — переключить вывод. RGB-клавиши ничего не делают, если нет подсветки.</p>
<p>Хочешь поменять: язык-сочетание, тайминг 200 мс, слой мыши и т.п. — файл <code>miryoku/custom_config.h</code> в твоём репозитории <code>maximmihin/zmk-config-fuji44</code>, затем push и перепрошивка обеих половинок. Подробности — в README.md.</p>
<p>Слой EXTRA — копия базового (QWERTY). Полная документация: <a href="https://github.com/manna-harbour/miryoku">manna-harbour/miryoku</a>.</p>
</footer></div></body></html>
'''

sections = []
sections.append('<h2>Базовый слой</h2>')
sections.append(board_html(dict(id='base', how='Просто печатаешь: QWERTY (крупно) / ЙЦУКЕН (мелко, при русской раскладке ОС). На домашнем ряду — модификаторы, у тумблеров — слои. Внешние тумблеры: [ (Х) и ; (Ж) тапом, ] (Ъ) и ` (Ё) удержанием.',
                                 left=BASE_LEFT, right=BASE_RIGHT, lthumbs=BASE_LTHUMBS, rthumbs=BASE_RTHUMBS)))
for layer in (NAV, NUM, SYM, FUN, MEDIA, BUTTON, MOUSE, TAP):
    sections.append(f'<h2>{layer["title"]}</h2>')
    sections.append(board_html(layer))

html = HTML_HEAD + ''.join(sections) + HTML_FOOT

import os
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for path in [os.path.expanduser('~/Desktop/Fuji44_cheatsheet.html'),
             os.path.join(REPO, 'cheatsheet.html')]:
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(path, os.path.getsize(path), 'bytes')
