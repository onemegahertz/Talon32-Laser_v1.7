# -*- coding: utf-8 -*-
"""Генерация картинок и графиков для презентации о хоккее."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Rectangle, Polygon, FancyArrowPatch
from PIL import Image, ImageDraw

OUT = "/workspace/hockey_assets"
plt.rcParams["font.family"] = "DejaVu Sans"
NAVY = "#0b3d91"; BLUE = "#1f77b4"; RED = "#d62728"; GREEN = "#2ca02c"
ICE = "#eaf4fb"

# ---------------- 1. Рисунок: хоккеист (для титульного слайда) ----------------
fig, ax = plt.subplots(figsize=(6, 6))
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off"); fig.patch.set_facecolor("white")
# коньки
for x in (4.2, 5.4):
    ax.add_patch(Rectangle((x, 0.9), 0.9, 0.5, color="#333"))
    ax.add_patch(Rectangle((x-0.1, 0.6), 1.1, 0.15, color="#999"))
# ноги
ax.plot([4.6, 4.8, 5.6], [1.4, 3.0, 1.4], color=NAVY, lw=14, solid_capstyle="round")
# туловище
ax.plot([5.2, 5.6], [3.0, 5.6], color=RED, lw=22, solid_capstyle="round")
# руки
ax.plot([5.5, 6.6], [5.0, 4.0], color=RED, lw=10, solid_capstyle="round")
ax.plot([5.5, 6.2], [5.2, 6.2], color=RED, lw=10, solid_capstyle="round")
# клюшка
ax.plot([6.2, 7.6], [6.2, 1.6], color="#8b5a2b", lw=5)
ax.add_patch(Polygon([[7.6,1.6],[8.6,1.3],[8.6,0.9],[7.45,1.3]], color="#8b5a2b"))
# шайба
ax.add_patch(Circle((9.0, 0.8), 0.35, color="black"))
# голова + шлем
ax.add_patch(Circle((5.7, 6.5), 0.75, color="#ffd9b3"))
ax.add_patch(Circle((5.7, 6.7), 0.78, color=NAVY))
ax.add_patch(Rectangle((5.0, 6.4), 1.5, 0.25, color="#ccc", alpha=0.8))
# буквы П и М
ax.text(2.0, 8.5, "П", fontsize=48, color=GREEN, weight="bold", ha="center")
ax.text(8.0, 8.5, "М", fontsize=48, color=RED, weight="bold", ha="center")
ax.text(5, 9.4, "ХОККЕЙ", fontsize=26, color=NAVY, weight="bold", ha="center")
fig.savefig(f"{OUT}/player.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ---------------- 2. Схема площадки с позициями ----------------
fig, ax = plt.subplots(figsize=(10, 5.6))
ax.add_patch(Rectangle((0, 0), 20, 8.5, fc=ICE, ec="#aaa", lw=2))
for xc in (0, 20):
    for yc, r in ((0, 4.25), (8.5, 4.25)):
        pass
# синяя и красные линии
ax.axvline(10, color=BLUE, lw=3); ax.axvline(5, color=RED, lw=3); ax.axvline(15, color=RED, lw=3)
ax.axvline(10, color="red", lw=1.5, ls=(0,(4,4)))
# круги вбрасывания
for (x, y) in [(3,2),(3,6.5),(17,2),(17,6.5),(7,2),(7,6.5),(13,2),(13,6.5)]:
    ax.add_patch(Circle((x, y), 0.6, fill=False, ec=RED, lw=1.5))
ax.add_patch(Circle((10, 4.25), 0.9, fill=False, ec=BLUE, lw=2))
# ворота
for gx in (0.4, 19.6):
    ax.add_patch(Rectangle((gx-0.25, 3.5), 0.5, 1.5, fill=False, ec="black", lw=2.5))
# игроки
skaters = {"Л": [(2.5,4.25,"LW"),(6,1.5,"C"),(6,7,"RW"),(8.5,3,"D"),(8.5,5.5,"D"),(1.2,4.25,"GK")],
           "R": [(17.5,4.25,"LW"),(14,1.5,"C"),(14,7,"RW"),(11.5,3,"D"),(11.5,5.5,"D"),(18.8,4.25,"GK")]}
for team, pts in skaters.items():
    col = NAVY if team=="L" else RED
    for x, y, role in pts:
        c = "#ffd700" if role=="GK" else col
        ax.add_patch(Circle((x,y), 0.45, color=c, ec="black"))
        ax.text(x, y, {"LW":"Н","C":"З","RW":"Н","D":"З","GK":"В"}[role], ha="center", va="center",
                fontsize=9, weight="bold", color="white" if c!="gold" else "black")
# шайба
ax.add_patch(Circle((10, 4.25), 0.18, color="black"))
ax.set_title("Хоккейная площадка: 3 нападающих, 2 защитника, вратарь", fontsize=14, color=NAVY, weight="bold")
ax.set_xlim(-0.5, 20.5); ax.set_ylim(-0.5, 9); ax.axis("off")
fig.tight_layout(); fig.savefig(f"{OUT}/rink.png", dpi=150); plt.close(fig)

# ---------------- 3. График: польза для здоровья (雷达/столбчатый) ----------------
cats = ["Выносливость", "Сила ног", "Скорость", "Координация", "Командность", "Иммунитет"]
vals = [9, 8.5, 9, 7.5, 8.5, 7]
fig, ax = plt.subplots(figsize=(8, 4.6))
bars = ax.bar(cats, vals, color=[GREEN]*6, edgecolor="black")
for b, v in zip(bars, vals):
    ax.text(b.get_x()+b.get_width()/2, v+0.15, f"{v}", ha="center", fontsize=11, weight="bold")
ax.set_ylim(0, 10); ax.set_ylabel("Уровень развития (из 10)")
ax.set_title("Как хоккей развивает организм", fontsize=15, weight="bold", color=NAVY)
ax.spines[["top","right"]].set_visible(False)
plt.xticks(rotation=20, ha="right"); fig.tight_layout()
fig.savefig(f"{OUT}/health_bar.png", dpi=150); plt.close(fig)

# ---------------- 4. Круговая диаграмма: травмы ----------------
labels = ["Ушибы и растяжения", "Рассечения", "Травмы зубов", "Переломы", "Сотрясения", "Прочее"]
sizes = [45, 18, 12, 10, 8, 7]
colors = ["#ffcc66", RED, "#8d6e63", "#7f7f7f", "#c0392b", "#aec7e8"]
fig, ax = plt.subplots(figsize=(7.6, 5))
w, _, at = ax.pie(sizes, labels=labels, autopct="%1.0f%%", startangle=90,
                  colors=colors, textprops={"fontsize": 10}, pctdistance=0.75)
for t in at: t.set_fontweight("bold")
ax.set_title("Какие травмы чаще всего получают хоккеисты (%)", fontsize=14, weight="bold", color=NAVY)
fig.tight_layout(); fig.savefig(f"{OUT}/injuries_pie.png", dpi=150); plt.close(fig)

# ---------------- 5. Сравнение видов спорта (группированные столбцы) ----------------
sports = ["Хоккей", "Футбол", "Баскетбол", "Плавание", "Теннис"]
speed = [9, 8, 7, 6, 7]; contact = [9, 6, 4, 1, 1]; fun = [9, 9, 8, 7, 7]
x = np.arange(len(sports)); wdt = 0.26
fig, ax = plt.subplots(figsize=(8.6, 4.8))
ax.bar(x-wdt, speed, wdt, label="Скорость", color=BLUE)
ax.bar(x, contact, wdt, label="Контактность", color=RED)
ax.bar(x+wdt, fun, wdt, label="Зрелищность", color="#ffb300")
ax.set_xticks(x); ax.set_xticklabels(sports); ax.set_ylim(0, 10)
ax.set_ylabel("Оценка (из 10)"); ax.legend()
ax.set_title("Хоккей vs другие виды спорта", fontsize=15, weight="bold", color=NAVY)
ax.spines[["top","right"]].set_visible(False)
fig.tight_layout(); fig.savefig(f"{OUT}/compare_sports.png", dpi=150); plt.close(fig)

# ---------------- 6. Линейный график: популярность в России ----------------
years = list(range(2015, 2026))
players = [46, 52, 58, 64, 70, 76, 82, 88, 95, 104, 112]  # условно, тыс. занимающихся
fig, ax = plt.subplots(figsize=(8.6, 4.6))
ax.plot(years, players, marker="o", lw=3, color=NAVY)
ax.fill_between(years, players, color=BLUE, alpha=0.2)
for xx, yy in zip(years[::2], players[::2]):
    ax.annotate(str(yy), (xx, yy), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=9)
ax.set_title("Число занимающихся хоккеем в России (условные данные, тыс. чел.)",
             fontsize=13, weight="bold", color=NAVY)
ax.set_xlabel("Год"); ax.set_ylabel("Тыс. человек")
ax.spines[["top","right"]].set_visible(False)
fig.tight_layout(); fig.savefig(f"{OUT}/popularity_line.png", dpi=150); plt.close(fig)

# ---------------- 7. Столбчатый: затраты на секцию ----------------
items = ["Коньки", "Клюшка", "Форма и шлем", "Защита", "Аренда льда", "Тренер/мес"]
costs = [25, 12, 15, 20, 10, 15]  # тыс. руб.
fig, ax = plt.subplots(figsize=(8.6, 4.6))
bars = ax.barh(items[::-1], costs[::-1], color=["#ef6c00","#8e24aa",BLUE,GREEN,RED,"#455a64"][::-1])
for b, v in zip(bars, costs[::-1]):
    ax.text(v+0.5, b.get_y()+b.get_height()/2, f"{v} т.₽", va="center", fontsize=10, weight="bold")
ax.set_xlim(0, 30)
ax.set_title("Примерные расходы на экипировку и занятия (тыс. ₽)", fontsize=14, weight="bold", color=NAVY)
ax.spines[["top","right"]].set_visible(False)
fig.tight_layout(); fig.savefig(f"{OUT}/cost_bar.png", dpi=150); plt.close(fig)

# ---------------- 8. Иконки плюс/минус (PIL) ----------------
def badge(path, sign, color):
    img = Image.new("RGBA", (300, 300), (0,0,0,0))
    d = ImageDraw.Draw(img)
    d.ellipse((10,10,290,290), fill=color, outline="white", width=8)
    d.rectangle((75,138,225,162), fill="white")
    if sign == "+":
        d.rectangle((138,75,162,225), fill="white")
    img.save(path)
badge(f"{OUT}/plus.png", "+", "#2e7d32")
badge(f"{OUT}/minus.png", "-", "#c62828")

# ---------------- 9. Щит-эмблема ----------------
fig, ax = plt.subplots(figsize=(4, 4))
ax.axis("off")
shield = Polygon([[2,0.2],[3.6,0.9],[3.6,2.6],[2,3.8],[0.4,2.6],[0.4,0.9]], closed=True,
                 facecolor=NAVY, edgecolor="gold", lw=4)
ax.add_patch(shield)
ax.add_patch(Circle((2, 2.0), 0.55, color="white"))
ax.add_patch(Circle((2, 2.0), 0.22, color="black"))
ax.plot([1.2, 2.8], [1.1, 1.1], color="gold", lw=3)
ax.text(2, 3.1, "П+М", ha="center", fontsize=16, color="gold", weight="bold")
ax.set_xlim(0, 4); ax.set_ylim(0, 4)
fig.savefig(f"{OUT}/shield.png", dpi=150, transparent=True); plt.close(fig)

print("Images done")
