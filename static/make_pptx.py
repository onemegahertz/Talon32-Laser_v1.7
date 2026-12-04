# -*- coding: utf-8 -*-
"""Презентация PowerPoint: Плюсы и минусы хоккея (10 слайдов)."""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image

A = "/workspace/hockey_assets"
NAVY = RGBColor(0x0B, 0x3D, 0x91)
BLUE = RGBColor(0x1F, 0x77, 0xB4)
LBLUE = RGBColor(0xEA, 0xF4, 0xFB)
RED = RGBColor(0xD6, 0x27, 0x28)
GREEN = RGBColor(0x2C, 0xA0, 0x2C)
DARK = RGBColor(0x21, 0x21, 0x21)
GOLD = RGBColor(0xFF, 0xC1, 0x07)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
SW, SH = prs.slide_width, prs.slide_height

def add_slide(bg=WHITE):
    s = prs.slides.add_slide(BLANK)
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SW, SH)
    r.fill.solid(); r.fill.fore_color.rgb = bg; r.line.fill.background()
    r.shadow.inherit = False
    return s

def txt(slide, l, t, w, h, text, size=18, color=DARK, bold=False, align=PP_ALIGN.LEFT,
        font="Arial", anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(l, t, w, h)
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = ln; p.alignment = align
        for run in p.runs:
            run.font.size = Pt(size); run.font.color.rgb = color
            run.font.bold = bold; run.font.name = font
    return tb

def header(slide, title, num):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SW, Inches(1.0))
    bar.fill.solid(); bar.fill.fore_color.rgb = NAVY; bar.line.fill.background()
    bar.shadow.inherit = False
    txt(slide, Inches(0.4), Inches(0.12), Inches(11.2), Inches(0.8), title,
        size=30, color=WHITE, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    c = slide.shapes.add_shape(MSO_SHAPE.OVAL, SW - Inches(0.95), Inches(0.18), Inches(0.64), Inches(0.64))
    c.fill.solid(); c.fill.fore_color.rgb = GOLD; c.line.fill.background(); c.shadow.inherit = False
    tf = c.text_frame; tf.word_wrap = False
    p = tf.paragraphs[0]; p.text = str(num); p.alignment = PP_ALIGN.CENTER
    for r in p.runs: r.font.size = Pt(18); r.font.bold = True; r.font.color.rgb = NAVY

def pic_fit(slide, path, l, t, max_w, max_h, center=True):
    im = Image.open(path); iw, ih = im.size
    scale = min(max_w / iw, max_h / ih)
    w, h = int(iw * scale), int(ih * scale)
    if center:
        l = l + int((max_w - w) / 2); t = t + int((max_h - h) / 2)
    return slide.shapes.add_picture(path, l, t, w, h)

def bullets(slide, l, t, w, h, items, size=17, gap=6, color=DARK):
    tb = slide.shapes.add_textbox(l, t, w, h)
    tf = tb.text_frame; tf.word_wrap = True
    for i, (mark, col, text) in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(gap)
        r1 = p.add_run(); r1.text = mark + " "
        r1.font.size = Pt(size); r1.font.bold = True; r1.font.color.rgb = col; r1.font.name = "Arial"
        r2 = p.add_run(); r2.text = text
        r2.font.size = Pt(size); r2.font.color.rgb = color; r2.font.name = "Arial"
    return tb

# ================= СЛАЙД 1 — Титульный =================
s = add_slide(NAVY)
strip = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(6.55), SW, Inches(0.95))
strip.fill.solid(); strip.fill.fore_color.rgb = RGBColor(0x08,0x2C,0x6B); strip.line.fill.background(); strip.shadow.inherit=False
txt(s, Inches(0.8), Inches(1.15), Inches(8.2), Inches(1.6), "ХОККЕЙ:", size=54, color=GOLD, bold=True)
txt(s, Inches(0.8), Inches(2.25), Inches(8.6), Inches(1.8), "ПЛЮСЫ И МИНУСЫ", size=48, color=WHITE, bold=True)
ln = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.85), Inches(3.45), Inches(4.2), Pt(4))
ln.fill.solid(); ln.fill.fore_color.rgb = RED; ln.line.fill.background(); ln.shadow.inherit=False
txt(s, Inches(0.8), Inches(4.15), Inches(7.6), Inches(2.2),
    "Проект по физкультуре\n\nВыполнил: Ученик 5 класса Школы 1055\nМаксим Антонович Максимов\n\nГод: 2026",
    size=20, color=WHITE)
pic_fit(s, f"{A}/player.png", Inches(8.9), Inches(1.3), Inches(4.1), Inches(4.6))
pic_fit(s, f"{A}/shield.png", Inches(9.7), Inches(5.35), Inches(1.9), Inches(1.5))

# ================= СЛАЙД 2 — Что такое хоккей =================
s = add_slide(LBLUE)
header(s, "Что такое хоккей?", 2)
bullets(s, Inches(0.5), Inches(1.3), Inches(5.6), Inches(5.4), [
    ("•", BLUE, "Хоккей — командная спортивная игра на льду с клюшками и шайбой."),
    ("•", BLUE, "На площадке играют 2 команды по 6 человек: 3 нападающих, 2 защитника и вратарь."),
    ("•", BLUE, "Матч длится 3 периода по 20 минут чистого времени."),
    ("•", BLUE, "Цель — забросить шайбу в ворота соперника больше раз, чем он."),
    ("•", BLUE, "В России хоккей — один из самых популярных видов спорта, «второй после футбола»."),
    ("★", GOLD, "Знаменитый клуб — ЦСКА, а лучший российский тренер — В.А. Тарасов."),
], size=17, gap=10)
pic_fit(s, f"{A}/rink.png", Inches(6.3), Inches(1.5), Inches(6.7), Inches(4.2))
txt(s, Inches(6.3), Inches(5.9), Inches(6.7), Inches(0.9),
    "Схема площадки: синяя линия делит её на зоны, красные — ворота и круги вбрасывания.",
    size=13, color=RGBColor(0x44,0x44,0x44), align=PP_ALIGN.CENTER)

# ================= СЛАЙД 3 — Плюсы: здоровье =================
s = add_slide(WHITE)
header(s, "Плюс №1. Хоккей укрепляет здоровье", 3)
bullets(s, Inches(0.5), Inches(1.35), Inches(5.4), Inches(5.2), [
    ("+", GREEN, "Тренируются почти все мышцы тела: ноги, пресс, руки, спина."),
    ("+", GREEN, "Развивается выносливость — игрок за матч пробегает на коньках 6–8 км."),
    ("+", GREEN, "Укрепляется сердце, лёгкие и иммунитет."),
    ("+", GREEN, "Развиваются скорость, ловкость и координация."),
    ("+", GREEN, "Занятия на льду закаляют организм и учат не бояться падений."),
], size=17, gap=10)
pic_fit(s, f"{A}/health_bar.png", Inches(6.1), Inches(1.4), Inches(6.9), Inches(5.4))

# ================= СЛАЙД 4 — Плюсы: характер и друзья =================
s = add_slide(WHITE)
header(s, "Плюс №2. Характер, друзья и команда", 4)
bullets(s, Inches(0.5), Inches(1.35), Inches(5.9), Inches(5.2), [
    ("+", GREEN, "Хоккей учит работать в команде и доверять друзьям."),
    ("+", GREEN, "Воспитывает дисциплину: тренировки — даже когда лень!"),
    ("+", GREEN, "Учит побеждать без гордости и проигрывать без обид."),
    ("+", GREEN, "Развивает смелость, волю к победе и лидерские качества."),
    ("+", GREEN, "Хоккеисты становятся сильными, быстрыми и уверенными в себе."),
], size=17, gap=10)
pic_fit(s, f"{A}/compare_sports.png", Inches(6.6), Inches(1.5), Inches(6.4), Inches(4.6))
txt(s, Inches(6.6), Inches(6.2), Inches(6.4), Inches(0.8),
    "По скорости и зрелищности хоккей — один из лидеров среди спортивных игр.",
    size=13, color=RGBColor(0x44,0x44,0x44), align=PP_ALIGN.CENTER)

# ================= СЛАЙД 5 — Минусы: травмы =================
s = add_slide(WHITE)
header(s, "Минус №1. Хоккей — травмоопасная игра", 5)
bullets(s, Inches(0.5), Inches(1.35), Inches(5.6), Inches(5.2), [
    ("−", RED, "Игроки часто сталкиваются друг с другом и падают на лёд."),
    ("−", RED, "Твёрдая резиновая шайба может сильно ударить."),
    ("−", RED, "Бывают ушибы, растяжения, переломы и сотрясения."),
    ("−", RED, "Из-за этого нужна тяжёлая защита: шлем, маска, щитки."),
    ("!", GOLD, "Но при правильной экипировке и тренировках риск травм снижается!"),
], size=17, gap=10)
pic_fit(s, f"{A}/injuries_pie.png", Inches(6.3), Inches(1.4), Inches(6.7), Inches(5.5))

# ================= СЛАЙД 6 — Минусы: дорого и долго =================
s = add_slide(WHITE)
header(s, "Минус №2. Дорого и много времени", 6)
bullets(s, Inches(0.5), Inches(1.35), Inches(5.7), Inches(5.2), [
    ("−", RED, "Экипировка стоит дорого: коньки, форма, шлем, клюшка."),
    ("−", RED, "Ледовые арены есть не в каждом дворе — далеко ездить на тренировки."),
    ("−", RED, "Тренировки 4–5 раз в неделю, плюс ранние подъёмы."),
    ("−", RED, "Зимой холодно, летом — конкуренция за лёд с другими секциями."),
    ("−", RED, "Не везде найдётся бесплатная секция — часто занятия платные."),
], size=17, gap=10)
pic_fit(s, f"{A}/cost_bar.png", Inches(6.4), Inches(1.5), Inches(6.6), Inches(5.2))

# ================= СЛАЙД 7 — Интересные факты =================
s = add_slide(LBLUE)
header(s, "Интересные факты о хоккее", 7)
cards = [
    ("🏒 Скорость", "Шайба летит со скоростью более 160 км/ч — быстрее гоночного болида в городе!"),
    ("⚡ Коньки", "Хороший хоккеист разгоняется на льду до 35–40 км/ч."),
    ("🥅 История", "Современный хоккей придумали в Канаде более 150 лет назад."),
    ("🇷🇺 Россия", "Сборная СССР 7 раз становилась олимпийским чемпионом по хоккею."),
    ("🧊 Лёд", "Площадка-«коробка» занимает почти полгектара, а лёд охлаждают специальные машины."),
    ("🛡 Защита", "Вратарская экипировка весит около 10 кг — это почти целая собака!"),
]
for i, (t_, d_) in enumerate(cards):
    row, col = divmod(i, 2)
    l = Inches(0.5 + col * 6.35); t = Inches(1.35 + row * 1.95)
    card = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, l, t, Inches(6.0), Inches(1.75))
    card.fill.solid(); card.fill.fore_color.rgb = WHITE
    card.line.color.rgb = BLUE; card.line.width = Pt(1.5); card.shadow.inherit = False
    txt(s, l + Inches(0.25), t + Inches(0.12), Inches(5.6), Inches(0.5), t_, size=17, color=NAVY, bold=True)
    txt(s, l + Inches(0.25), t + Inches(0.62), Inches(5.6), Inches(1.05), d_, size=14, color=DARK)

# ================= СЛАЙД 8 — Сравнение плюсов и минусов =================
s = add_slide(WHITE)
header(s, "Сравним: плюсы против минусов", 8)
col1 = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(1.3), Inches(6.0), Inches(5.5))
col1.fill.solid(); col1.fill.fore_color.rgb = RGBColor(0xE8,0xF5,0xE9)
col1.line.color.rgb = GREEN; col1.line.width = Pt(2); col1.shadow.inherit = False
col2 = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.85), Inches(1.3), Inches(6.0), Inches(5.5))
col2.fill.solid(); col2.fill.fore_color.rgb = RGBColor(0xFF,0xEB,0xEE)
col2.line.color.rgb = RED; col2.line.width = Pt(2); col2.shadow.inherit = False
pic_fit(s, f"{A}/plus.png", Inches(3.05), Inches(1.45), Inches(0.9), Inches(0.9), center=False)
pic_fit(s, f"{A}/minus.png", Inches(9.4), Inches(1.45), Inches(0.9), Inches(0.9), center=False)
txt(s, Inches(0.5), Inches(2.4), Inches(6.0), Inches(0.5), "ПЛЮСЫ", size=22, color=GREEN, bold=True, align=PP_ALIGN.CENTER)
txt(s, Inches(6.85), Inches(2.4), Inches(6.0), Inches(0.5), "МИНУСЫ", size=22, color=RED, bold=True, align=PP_ALIGN.CENTER)
pluses = ["Крепкое здоровье и сила", "Друзья и команда", "Характер и дисциплина",
          "Очень зрелищная игра", "Можно стать знаменитым"]
minuses = ["Риск травм", "Дорогая экипировка", "Много времени на тренировки",
           "Холодно и далеко ездить", "Жёсткая конкуренция в командах"]
bullets(s, Inches(1.0), Inches(3.0), Inches(5.2), Inches(3.6),
        [("+", GREEN, x) for x in pluses], size=16, gap=10)
bullets(s, Inches(7.35), Inches(3.0), Inches(5.2), Inches(3.6),
        [("−", RED, x) for x in minuses], size=16, gap=10)

# ================= СЛАЙД 9 — Популярность и выводы =================
s = add_slide(WHITE)
header(s, "Популярность хоккея и наш вывод", 9)
pic_fit(s, f"{A}/popularity_line.png", Inches(0.4), Inches(1.35), Inches(6.6), Inches(4.4))
txt(s, Inches(0.4), Inches(5.9), Inches(6.6), Inches(1.0),
    "Каждый год в России хоккеем занимаются всё больше детей — открываются новые ледовые арены.",
    size=14, color=RGBColor(0x44,0x44,0x44), align=PP_ALIGN.CENTER)
box = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.3), Inches(1.4), Inches(5.6), Inches(5.4))
box.fill.solid(); box.fill.fore_color.rgb = LBLUE
box.line.color.rgb = NAVY; box.line.width = Pt(2); box.shadow.inherit = False
txt(s, Inches(7.6), Inches(1.6), Inches(5.0), Inches(0.6), "ВЫВОД", size=24, color=NAVY, bold=True, align=PP_ALIGN.CENTER)
txt(s, Inches(7.6), Inches(2.3), Inches(5.0), Inches(4.3),
    "Плюсов у хоккея больше, чем минусов!\n\n"
    "Если соблюдать правила, носить защиту и хорошо тренироваться, травмы будут не страшны.\n\n"
    "Хоккей делает человека сильным, смелым и дружным. Я советую попробовать встать на коньки каждому!",
    size=16, color=DARK, align=PP_ALIGN.CENTER)

# ================= СЛАЙД 10 — Спасибо =================
s = add_slide(NAVY)
band = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(3.0), SW, Inches(0.06))
band.fill.solid(); band.fill.fore_color.rgb = GOLD; band.line.fill.background(); band.shadow.inherit=False
txt(s, Inches(0), Inches(1.7), SW, Inches(1.2), "СПАСИБО ЗА ВНИМАНИЕ!",
    size=48, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
txt(s, Inches(0), Inches(3.35), SW, Inches(0.8), "Вопросы?", size=30, color=GOLD, bold=True, align=PP_ALIGN.CENTER)
pic_fit(s, f"{A}/player.png", Inches(4.9), Inches(4.15), Inches(3.5), Inches(2.6))
txt(s, Inches(0), Inches(6.85), SW, Inches(0.5),
    "Максимов Максим Антонович • 5 класс • Школа №1055", size=16, color=WHITE, align=PP_ALIGN.CENTER)

out = "/workspace/Плюсы_и_минусы_хоккея.pptx"
prs.save(out)
print("Saved:", out, "slides:", len(prs.slides.__iter__.__self__._sldIdLst))
