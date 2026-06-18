init python:
    archive_files = [
        {
            "id": "mirror",
            "no": "01",
            "title": "镜中编号",
            "status": "身份字段",
            "desc": "走廊、镜面、编号 37。第一处自我命名记录。",
            "thumb": "images/LTGZ2AVGL5UEL.info/远旅 02 - 少言的信_thumbnail.png",
        },
        {
            "id": "greenhouse",
            "no": "02",
            "title": "温室处方",
            "status": "医疗字段",
            "desc": "药剂杯、涂黑配方，以及一段被保护起来的痛感。",
            "thumb": "images/LTGT7WSB8MXPX.info/苏芙比 02 - 另一侧的世界_thumbnail.png",
        },
        {
            "id": "platform",
            "no": "03",
            "title": "末班车票",
            "status": "移动轨迹",
            "desc": "雨夜、车灯、城市循环路线。背面有一条警告。",
            "thumb": "images/LTGT1NH5M6LXO.info/泥鯭的士 01 - 初始_thumbnail.png",
        },
        {
            "id": "sealed",
            "no": "04",
            "title": "燃点证词",
            "status": "高危碎片",
            "desc": "事故现场的火光。该证词可能改写出口方向。",
            "thumb": "images/LTGT09AB1VWDD.info/可燃点 01 - 初始_thumbnail.png",
        },
    ]

screen atmosphere(tone="archive"):
    zorder 5

    $ tint = {
        "archive": "#101d2a33",
        "blue": "#17345a33",
        "green": "#17453633",
        "amber": "#4a351733",
        "red": "#5a1e1733",
    }.get(tone, "#101d2a33")

    add Solid(tint)

    for i in range(6):
        frame:
            background Solid("#dce9f80b")
            xpos 420 + i * 205
            ypos 112 + (i % 3) * 88
            xsize 138
            ysize 2

    for i in range(4):
        frame:
            background Solid("#8fb8ff10")
            xpos 1180 + i * 96
            ypos 250 + i * 118
            xsize 1
            ysize 180

screen archive_overlay(chapter, title):
    zorder 80

    frame:
        background Solid("#08111ccc")
        xalign 0.0
        yalign 0.0
        xsize 1920
        ysize 74
        padding (34, 0, 34, 0)

        hbox:
            yalign 0.5
            spacing 26

            text "ARCHIVE [chapter]" style "archive_overlay_code"
            text title style "archive_overlay_title"
            text "完整度 [archive_progress]/3" style "archive_overlay_meta"
            text "最后动作：[last_action]" style "archive_overlay_meta"

screen memory_index():
    modal True
    tag menu

    add Solid("#061018")

    add "images/37/37 01 - 初始.png":
        xalign 0.04
        yalign 1.0
        zoom 0.72
        alpha 0.24

    frame:
        background Solid("#0b1621")
        xsize 330
        yfill True
        padding (36, 42, 24, 42)

        vbox:
            spacing 18

            text "37" style "archive_side_title"
            text "记忆索引 / 临时恢复协议" style "archive_side_subtitle"

            null height 28

            text "PROGRESS" style "archive_micro"
            bar value StaticValue(archive_progress, 3):
                xsize 240
                ysize 10
                left_bar Solid("#b7d5ff")
                right_bar Solid("#243648")

            text "[archive_progress] / 3 FILES" style "archive_side_subtitle"
            text "CLUES [len(clue_log)]" style "archive_side_subtitle"

            null height 46

            textbutton "线索簿":
                style "archive_nav_button"
                action ShowMenu("clue_log_screen")

            textbutton "返回标题":
                style "archive_nav_button"
                action MainMenu()

    frame:
        background None
        xpos 390
        ypos 80
        xsize 1460
        ysize 900

        vbox:
            spacing 28

            hbox:
                spacing 18
                ysize 118

                vbox:
                    spacing 8
                    text "记忆档案室" style "archive_page_title"
                    text "选择一个闪烁文件。处理三个碎片后，系统将生成你的出口。" style "archive_page_desc"

                null width 120

                frame:
                    background Solid("#12202dcc")
                    xsize 310
                    ysize 84
                    padding (18, 12, 18, 12)
                    vbox:
                        text "引导者" style "archive_micro"
                        text "十四行诗" style "archive_stat"

            grid 2 2:
                spacing 26

                for f in archive_files:
                    $ done = f["id"] in opened_files

                    button:
                        style "archive_card_button"
                        sensitive not done
                        action Return(f["id"])

                        has fixed

                        add Solid("#0d1b27") xsize 690 ysize 300

                        if done:
                            add Solid("#05080acc") xsize 690 ysize 300
                        else:
                            add Solid("#15283a") xsize 690 ysize 6

                        add f["thumb"]:
                            xpos 28
                            ypos 34
                            xsize 156
                            ysize 156
                            fit "contain"
                            alpha (0.35 if done else 1.0)

                        vbox:
                            xpos 214
                            ypos 34
                            xsize 420
                            spacing 10

                            hbox:
                                spacing 12
                                text "FILE " + f["no"] style "archive_file_no"
                                text ("已归档" if done else f["status"]) style ("archive_done" if done else "archive_file_status")

                            text f["title"] style "archive_card_title"
                            text f["desc"] style "archive_card_desc"

                            text ("LOCKED IN RECORD" if done else "OPEN / REVIEW / DECIDE") style "archive_micro"

screen clue_log_screen():
    tag menu

    use game_menu(_("线索簿"), scroll="viewport", spacing=16):
        if clue_log:
            vbox:
                spacing 16
                for c in clue_log:
                    frame:
                        background Solid("#0d1b27")
                        xsize 1200
                        padding (26, 20, 26, 20)
                        vbox:
                            spacing 8
                            text c["title"] style "archive_clue_title"
                            text c["body"] style "archive_clue_body"
        else:
            frame:
                background Solid("#0d1b27")
                xsize 980
                padding (28, 24, 28, 24)
                vbox:
                    spacing 8
                    text "尚无可用线索" style "archive_clue_title"
                    text "打开记忆碎片后，系统会把关键证词写入这里。" style "archive_clue_body"

screen recovery_report():
    modal True
    zorder 180

    add Solid("#020407ee")

    frame:
        background Solid("#0b1621")
        xalign 0.5
        yalign 0.5
        xsize 1040
        ysize 700
        padding (48, 42, 48, 42)

        vbox:
            spacing 22

            text "恢复报告" style "archive_page_title"
            text "CASE 37 / EXIT CALCULATION" style "archive_main_code"

            hbox:
                spacing 18
                frame:
                    background Solid("#101e2b")
                    xsize 285
                    padding (20, 16, 20, 16)
                    vbox:
                        text "碎片处理" style "archive_micro"
                        text "[archive_progress] / 3" style "archive_report_number"

                frame:
                    background Solid("#101e2b")
                    xsize 285
                    padding (20, 16, 20, 16)
                    vbox:
                        text "信任字段" style "archive_micro"
                        text "[trust_sonetto]" style "archive_report_number"

                frame:
                    background Solid("#101e2b")
                    xsize 285
                    padding (20, 16, 20, 16)
                    vbox:
                        text "销毁记录" style "archive_micro"
                        text ("YES" if erased_file else "NO") style "archive_report_number"

            text "系统将根据你的归档、销毁与追问记录生成出口。线索不会替你做决定，只负责证明你曾经看见过什么。" style "archive_clue_body"

            viewport:
                xsize 920
                ysize 230
                scrollbars "vertical"
                mousewheel True
                vbox:
                    spacing 10
                    for c in clue_log:
                        text "• " + c["title"] + "：" + c["body"] style "archive_report_line"

            textbutton "生成结论":
                xalign 1.0
                style "archive_primary_button"
                action Return()

screen say(who, what):
    window:
        id "window"
        style "archive_say_window"

        if who is not None:
            frame:
                id "namebox"
                style "archive_namebox"
                text who id "who" style "archive_say_label"

        text what id "what" style "archive_say_dialogue"

screen choice(items):
    style_prefix "archive_choice"

    vbox:
        xalign 0.5
        ypos 320
        spacing 18

        for i in items:
            textbutton i.caption action i.action

screen quick_menu():
    zorder 100

    if quick_menu:
        hbox:
            xalign 0.5
            yalign 1.0
            spacing 8

            textbutton _("回退") action Rollback() style "archive_quick_button"
            textbutton _("历史") action ShowMenu('history') style "archive_quick_button"
            textbutton _("快进") action Skip() alternate Skip(fast=True, confirm=True) style "archive_quick_button"
            textbutton _("自动") action Preference("auto-forward", "toggle") style "archive_quick_button"
            textbutton _("保存") action ShowMenu('save') style "archive_quick_button"
            textbutton _("读取") action ShowMenu('load') style "archive_quick_button"
            textbutton _("线索") action ShowMenu('clue_log_screen') style "archive_quick_button"
            textbutton _("设置") action ShowMenu('preferences') style "archive_quick_button"

screen navigation():
    vbox:
        xpos 48
        yalign 0.5
        spacing 10

        text "INDEX" style "archive_micro"

        if main_menu:
            textbutton _("打开档案") action Start() style "archive_nav_button"
        else:
            textbutton _("历史记录") action ShowMenu("history") style "archive_nav_button"
            textbutton _("线索簿") action ShowMenu("clue_log_screen") style "archive_nav_button"
            textbutton _("保存记录") action ShowMenu("save") style "archive_nav_button"

        textbutton _("读取记录") action ShowMenu("load") style "archive_nav_button"
        textbutton _("系统设置") action ShowMenu("preferences") style "archive_nav_button"
        textbutton _("关于") action ShowMenu("about") style "archive_nav_button"

        if not main_menu:
            textbutton _("标题档案") action MainMenu() style "archive_nav_button"

        if renpy.variant("pc"):
            textbutton _("退出") action Quit(confirm=not main_menu) style "archive_nav_button"

screen main_menu():
    tag menu

    add Solid("#061018")
    add "images/十四行诗/十四行诗 01 - 初始.png":
        xalign 0.92
        yalign 1.0
        zoom 0.58
        alpha 0.78

    frame:
        background Solid("#091622ee")
        xsize 360
        yfill True

    use navigation

    frame:
        background None
        xpos 440
        ypos 160
        xsize 820

        vbox:
            spacing 20
            text "记忆档案室" style "archive_main_title"
            text "CASE 37 / TEMPORARY SELF RECONSTRUCTION" style "archive_main_code"
            text "不是观看一段故事，而是决定哪些碎片仍然属于你。" style "archive_page_desc"

            hbox:
                spacing 14
                for label in ["归档", "销毁", "继续追问"]:
                    frame:
                        background Solid("#132536")
                        padding (18, 8, 18, 8)
                        text label style "archive_pill_text"

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):
    style_prefix "game_menu"

    add Solid("#061018")

    frame:
        background Solid("#091622ee")
        xsize 360
        yfill True

    use navigation

    textbutton _("返回"):
        xpos 48
        yalign 1.0
        yoffset -42
        style "archive_nav_button"
        action Return()

    frame:
        background None
        xpos 430
        ypos 64
        xsize 1360
        ysize 940

        vbox:
            spacing 28
            text title style "archive_page_title"

            if scroll == "viewport":
                viewport:
                    yinitial yinitial
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    pagekeys True
                    xsize 1320
                    ysize 800
                    vbox:
                        spacing spacing
                        transclude
            elif scroll == "vpgrid":
                vpgrid:
                    cols 1
                    yinitial yinitial
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    pagekeys True
                    xsize 1320
                    ysize 800
                    spacing spacing
                    transclude
            else:
                transclude

screen file_slots(title):
    default page_name_value = FilePageNameInputValue(pattern=_("第 {} 页"), auto=_("自动存档"), quick=_("快速存档"))

    use game_menu(title):
        fixed:
            order_reverse True

            button:
                key_events True
                xalign 0.0
                ypos 0
                action page_name_value.Toggle()

                input:
                    style "archive_page_desc"
                    value page_name_value

            grid gui.file_slot_cols gui.file_slot_rows:
                xpos 0
                ypos 70
                spacing 22
                for i in range(gui.file_slot_cols * gui.file_slot_rows):
                    $ slot = i + 1

                    button:
                        action FileAction(slot)
                        style "archive_slot_button"

                        has vbox
                        spacing 8

                        add FileScreenshot(slot):
                            xalign 0.5
                            xsize 330
                            ysize 186

                        text FileTime(slot, format=_("记录时间 %Y-%m-%d %H:%M"), empty=_("空白病例")) style "archive_slot_text"
                        text FileSaveName(slot) style "archive_slot_text"

                        key "save_delete" action FileDelete(slot)

            hbox:
                xalign 0.5
                yalign 1.0
                spacing 4

                textbutton _("<") action FilePagePrevious() style "archive_page_button"
                key "save_page_prev" action FilePagePrevious()

                if config.has_autosave:
                    textbutton _("A") action FilePage("auto") style "archive_page_button"

                if config.has_quicksave:
                    textbutton _("Q") action FilePage("quick") style "archive_page_button"

                for page in range(1, 10):
                    textbutton "[page]" action FilePage(page) style "archive_page_button"

                textbutton _(">") action FilePageNext() style "archive_page_button"
                key "save_page_next" action FilePageNext()

style archive_overlay_code is gui_text:
    size 22
    color "#8fb8ff"

style archive_overlay_title is gui_text:
    size 28
    color "#eef6ff"

style archive_overlay_meta is gui_text:
    size 22
    color "#8b9caf"

style archive_side_title is gui_text:
    size 76
    color "#eef6ff"

style archive_side_subtitle is gui_text:
    size 24
    color "#8b9caf"

style archive_micro is gui_text:
    size 18
    color "#5f7489"

style archive_page_title is gui_text:
    size 54
    color "#eef6ff"

style archive_page_desc is gui_text:
    size 26
    color "#aebdcc"

style archive_stat is gui_text:
    size 30
    color "#f0b39d"

style archive_nav_button is button:
    xsize 252
    ysize 48
    background Solid("#101e2b")
    hover_background Solid("#1c3852")
    padding (18, 6, 18, 6)

style archive_nav_button_text is button_text:
    size 24
    color "#aebdcc"
    hover_color "#ffffff"

style archive_card_button is button:
    xsize 690
    ysize 300
    background Solid("#0d1b27")
    hover_background Solid("#13283a")

style archive_file_no is gui_text:
    size 22
    color "#8fb8ff"

style archive_file_status is gui_text:
    size 22
    color "#f0b39d"

style archive_done is gui_text:
    size 22
    color "#637384"

style archive_card_title is gui_text:
    size 38
    color "#eef6ff"

style archive_card_desc is gui_text:
    size 24
    color "#aebdcc"

style archive_clue_title is gui_text:
    size 32
    color "#eef6ff"

style archive_clue_body is gui_text:
    size 25
    color "#aebdcc"
    line_spacing 4

style archive_report_number is gui_text:
    size 42
    color "#f0b39d"

style archive_report_line is gui_text:
    size 22
    color "#aebdcc"
    line_spacing 3

style archive_say_window is window:
    xalign 0.5
    yalign 1.0
    xsize 1540
    ysize 210
    background Solid("#e7edf2e8")
    padding (54, 30, 54, 28)

style archive_namebox is frame:
    xpos 0
    ypos -70
    background Solid("#d7e2ebf0")
    padding (22, 8, 22, 8)

style archive_say_label is say_label:
    size 30
    color "#101820"

style archive_say_dialogue is say_dialogue:
    xpos 0
    ypos 30
    xsize 1380
    size 33
    color "#111923"

style archive_choice_button is button:
    xsize 1120
    ysize 74
    background Solid("#102030e6")
    hover_background Solid("#28435e")
    padding (28, 12, 28, 12)

style archive_choice_button_text is button_text:
    size 30
    color "#dce9f8"
    hover_color "#ffffff"
    xalign 0.5

style archive_quick_button is button:
    background Solid("#091622cc")
    hover_background Solid("#1c3852")
    padding (16, 6, 16, 6)

style archive_quick_button_text is button_text:
    size 20
    color "#8b9caf"
    hover_color "#ffffff"

style archive_main_title is gui_text:
    size 82
    color "#eef6ff"

style archive_main_code is gui_text:
    size 24
    color "#8fb8ff"

style archive_pill_text is gui_text:
    size 24
    color "#dce9f8"

style archive_slot_button is button:
    xsize 390
    ysize 292
    background Solid("#0d1b27")
    hover_background Solid("#13283a")
    padding (26, 18, 26, 18)

style archive_slot_text is gui_text:
    size 21
    color "#aebdcc"
    textalign 0.5
    xalign 0.5

style archive_page_button is button:
    xsize 58
    ysize 46
    background Solid("#101e2b")
    hover_background Solid("#1c3852")

style archive_page_button_text is button_text:
    size 22
    color "#aebdcc"
    hover_color "#ffffff"
    xalign 0.5

style archive_primary_button is button:
    xsize 210
    ysize 56
    background Solid("#8fb8ff")
    hover_background Solid("#f0b39d")
    padding (20, 8, 20, 8)

style archive_primary_button_text is button_text:
    size 24
    color "#071018"
    hover_color "#071018"
    xalign 0.5
