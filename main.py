# -*- coding: utf-8 -*-
"""
圣诞节快乐 —— Kivy 图形界面版（可打包为 APK）
原脚本为终端程序，这里把 print/ascii 输出改写为界面控件与动画。
"""
import datetime
import random

from kivy.app import App
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.utils import get_color_from_hex

# ======== 在这里自定义 ========
NAME = "某某"
BIRTHDAY_MONTH = 12
BIRTHDAY_DAY = 25
# =============================

TREE_ART = (
    "      ★\n"
    "     /\\\n"
    "    /  \\\n"
    "   /    \\\n"
    "  /      \\\n"
    " /        \\\n"
    "/          \\\n"
    "____________\n"
    "     ||\n"
    "     ||\n"
    "  🎁🎁🎁🎁"
)

MESSAGES = [
    "以树为信，以光为诺，愿人间温暖常在。",
    "不必等雪落，树亮时，冬天就浪漫了。",
    "树顶的星，是今年最温柔的句号。",
    "愿你的冬天，有热可可，也有好梦。",
]


def days_until_birthday(today):
    this_year = datetime.date(today.year, BIRTHDAY_MONTH, BIRTHDAY_DAY)
    if this_year >= today:
        return (this_year - today).days, this_year
    next_year = datetime.date(today.year + 1, BIRTHDAY_MONTH, BIRTHDAY_DAY)
    return (next_year - today).days, next_year


class Root(BoxLayout):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.orientation = "vertical"
        self.padding = 24
        self.spacing = 12

        today = datetime.date.today()
        days, bday = days_until_birthday(today)
        self.is_today = (days == 0)

        # 标题
        self.title = Label(
            text="🎄 Merry Christmas 🎄",
            font_size="26sp",
            bold=True,
            color=get_color_from_hex("#D32F2F"),
            size_hint_y=None,
            height="48dp",
        )
        self.add_widget(self.title)

        # 圣诞树 / 倒计时
        if self.is_today:
            body = f"🎉🎉🎉 今天就是圣诞节！🎉🎉🎉\n\n{TREE_ART}"
        else:
            body = f"{TREE_ART}\n\n距离圣诞节（{bday}）还有\n【 {days} 】天 ⏳"
        self.body = Label(text=body, font_size="18sp", halign="center", valign="middle")
        self.body.bind(size=self.body.setter("text_size"))
        self.add_widget(self.body)

        # 祝福语轮换
        self.bless_idx = 0
        self.bless = Label(
            text=f"🎁 祝 {NAME} 圣诞快乐！",
            font_size="18sp",
            color=get_color_from_hex("#1B5E20"),
            halign="center",
            valign="middle",
        )
        self.bless.bind(size=self.bless.setter("text_size"))
        self.add_widget(self.bless)

        # 烟花行
        self.fw = Label(text="", font_size="22sp", size_hint_y=None, height="40dp")
        self.add_widget(self.fw)

        # 按钮
        self.btn = Button(
            text="✨ 点我放烟花 / 换祝福 ✨",
            font_size="18sp",
            size_hint_y=None,
            height="56dp",
            background_color=get_color_from_hex("#C62828"),
        )
        self.btn.bind(on_press=self.on_press)
        self.add_widget(self.btn)

        # 落款（保留原脚本信息）
        self.footer = Label(
            text="涛涛NB\n抖音号:37238308811 | QQ:2897585103\n本程序完全免费",
            font_size="12sp",
            color=get_color_from_hex("#888888"),
            halign="center",
            valign="middle",
            size_hint_y=None,
            height="56dp",
        )
        self.footer.bind(size=self.footer.setter("text_size"))
        self.add_widget(self.footer)

        # 定时烟花动画
        self.symbols = ["✨", "🎆", "🎉", "💥", "❤️", "🎊"]
        Clock.schedule_interval(self.fireworks, 0.3)

    def on_press(self, _btn):
        # 切换祝福语
        self.bless.text = "💖 " + MESSAGES[self.bless_idx % len(MESSAGES)]
        self.bless_idx += 1
        # 立刻炸一发
        self.fireworks(0)

    def fireworks(self, _dt):
        n = random.randint(8, 15)
        self.fw.text = "".join(random.choice(self.symbols) for _ in range(n))


class XmasApp(App):
    title = "圣诞快乐"

    def build(self):
        return Root()


if __name__ == "__main__":
    XmasApp().run()
