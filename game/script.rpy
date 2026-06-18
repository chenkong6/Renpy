define me = Character("我", color="#d8e6ff")
define guide = Character("十四行诗", color="#f0b39d")
define voyager = Character("远旅", color="#b9c8ff")
define sotheby = Character("苏芙比", color="#c8e8db")
define spark = Character("可燃点", color="#ffb08c")
define taxi = Character("泥鯭的士", color="#d5c1a8")
define system = Character("档案室", color="#8fb8ff")

init python:
    def add_clue(clue_id, title, body):
        if clue_id not in [c["id"] for c in clue_log]:
            clue_log.append({
                "id": clue_id,
                "title": title,
                "body": body,
            })

image bg archive = Transform("images/bg/archive_room.png", xysize=(1920, 1080))
image bg black = Solid("#020407")
image bg memory blue = Transform("images/bg/mirror_corridor.png", xysize=(1920, 1080))
image bg memory green = Transform("images/bg/greenhouse.png", xysize=(1920, 1080))
image bg memory red = Transform("images/bg/burned_archive.png", xysize=(1920, 1080))
image bg memory amber = Transform("images/bg/rain_platform.png", xysize=(1920, 1080))

image mc = "images/37/37 01 - 初始.png"
image sonetto = "images/十四行诗/十四行诗 01 - 初始.png"
image voyager = "images/LTGZ2AVGL5UEL.info/远旅 02 - 少言的信.png"
image sotheby = "images/LTGT7WSB8MXPX.info/苏芙比 02 - 另一侧的世界.png"
image spark = "images/LTGT09AB1VWDD.info/可燃点 01 - 初始.png"
image taxi = "images/LTGT1NH5M6LXO.info/泥鯭的士 01 - 初始.png"

default archive_progress = 0
default opened_files = set()
default clue_log = []
default trust_sonetto = 0
default erased_file = False
default last_action = "未处理"

transform character_left:
    xalign 0.18
    yalign 1.0
    zoom 0.58

transform character_center:
    xalign 0.5
    yalign 1.0
    zoom 0.58

transform character_right:
    xalign 0.82
    yalign 1.0
    zoom 0.58

transform witness_large:
    xalign 0.78
    yalign 1.0
    zoom 0.52

label start:

    $ archive_progress = 0
    $ opened_files = set()
    $ clue_log = []
    $ trust_sonetto = 0
    $ erased_file = False
    $ last_action = "未处理"

    play music "audio/archive_theme.mp3" fadein 1.5

    scene bg archive
    show screen atmosphere("archive")
    show screen archive_overlay("00", "身份重建")
    with dissolve

    system "身份文件损毁。"
    system "可用字段：{color=#d8e6ff}37{/color}。"
    system "称谓字段：{color=#d8e6ff}我{/color}。"

    show sonetto at character_right
    with dissolve

    guide "你醒得比记录里早了三分钟。"
    me "这里是哪？"
    guide "档案室。更准确地说，是你脑内残留记忆的临时索引。"
    guide "我是十四行诗。接下来，我会负责把你从这些碎片里带出去。"

    show mc at character_left
    with dissolve

    me "那个人……是我？"
    guide "是你的投影。不要盯太久。损坏的自我认知会反过来污染档案。"
    guide "现在选择一个碎片。你不是来旁观故事的，你要决定哪些记忆值得留下。"
    $ add_clue("identity-37", "编号 37", "系统只恢复出编号与第一人称。姓名字段仍为空。")

    call archive_loop

    hide screen archive_overlay
    hide screen atmosphere
    scene bg black
    with dissolve

    call screen recovery_report

    if archive_progress >= 3 and trust_sonetto >= 2 and not erased_file:
        system "结论：档案可恢复。"
        guide "你没有把痛苦删掉。很好，那说明你还愿意承认它属于你。"
        me "所以我可以离开了？"
        guide "可以。但下一次醒来，你会记得我。"
        call morse_gate
        system "END 01：归档者"
    elif erased_file:
        system "结论：关键字段被销毁。"
        guide "你亲手抹掉了一块自己。出口会打开，但它通向一个更安静的你。"
        me "安静也许不是坏事。"
        guide "也许。只是别把空白误认成自由。"
        system "END 02：空白页"
    else:
        system "结论：恢复失败。"
        guide "碎片还不够。你醒来以后，会再次忘记这间房间。"
        me "那你呢？"
        guide "我会留在索引里，等你下一次打开我。"
        system "END 03：未命名档案"

    stop music fadeout 2.0

    return

label morse_gate:

    scene bg archive
    show screen atmosphere("archive")
    show screen archive_overlay("FINAL", "出口校验")
    show sonetto at character_right
    with dissolve

    system "出口字段仍被加密。"
    guide "最后一道门不是问你是谁。"
    guide "它问你是否还能把噪声翻译成意义。"
    system "MORSE INPUT：{color=#8fb8ff}.---- ...-- -.... ....- .---- ....- --...{/color}"

    $ morse_answer = renpy.input("输入摩斯密码解密后的七位数字：", length=7, allow="0123456789")
    $ morse_answer = morse_answer.strip()

    if morse_answer == "1364147":
        $ add_clue("morse-exit", "出口校验码", "摩斯密码被解读为 1364147。归档者出口完全打开。")
        system "校验通过。"
        guide "1364147。很好，你没有把最后的声音听成杂音。"
        me "这串数字是什么意思？"
        guide "现在还不是答案。它是下一份档案的钥匙。"
    else:
        system "校验失败。"
        guide "你输入的是 [morse_answer]。档案室没有否认你，只是要求你再听一次。"

        menu:
            "重新解密。":
                jump morse_gate

            "强行归档。":
                $ add_clue("morse-forced", "未完成校验", "出口摩斯码未被正确解读，但档案被强行归档。")
                system "强行归档完成。出口稳定性降低。"

    hide screen archive_overlay
    return

label archive_loop:

    while archive_progress < 3:
        call screen memory_index
        $ selected_file = _return

        if selected_file == "mirror" and "mirror" not in opened_files:
            call file_mirror
        elif selected_file == "greenhouse" and "greenhouse" not in opened_files:
            call file_greenhouse
        elif selected_file == "platform" and "platform" not in opened_files:
            call file_platform
        elif selected_file == "sealed" and "sealed" not in opened_files:
            call file_sealed
        else:
            system "该碎片已处理。请选择仍在闪烁的文件。"

    return

label file_mirror:

    $ opened_files.add("mirror")
    $ archive_progress += 1
    $ last_action = "打开：镜中编号"

    scene bg memory blue
    show screen atmosphere("blue")
    show screen archive_overlay("01", "镜中编号")
    show voyager at witness_large
    with dissolve

    system "打开碎片 01：镜中编号。"
    voyager "我在走廊尽头见过你。你站在镜子前，像在等待另一个人先开口。"
    me "我说了什么？"
    voyager "你说：如果名字会骗人，编号会不会诚实一点。"
    guide "37，这是你第一次主动拒绝被别人命名。"
    $ add_clue("mirror-number", "镜中编号", "走廊尽头的镜子记录了 37 第一次拒绝被他人命名。")

    menu:
        "归档：承认“37”是我选择的编号。":
            $ trust_sonetto += 1
            $ last_action = "归档：镜中编号"
            $ add_clue("self-choice", "自我命名", "37 不是缺失姓名的替代品，而是一次主动选择。")
            guide "记录已归档。你的自我字段稳定了一点。"
            me "至少它不是别人塞给我的。"

        "继续追问：镜子里的另一个人是谁？":
            $ last_action = "追问：无脸者"
            $ add_clue("faceless-reflection", "无脸倒影", "镜中存在一个没有脸的人。十四行诗阻止继续追问。")
            voyager "她没有脸。或者说，你不肯让她拥有脸。"
            guide "追问会产生回声。现在还不是打开它的时候。"
            me "那就先把问题放进档案。"

    return

label file_greenhouse:

    $ opened_files.add("greenhouse")
    $ archive_progress += 1
    $ last_action = "打开：温室处方"

    scene bg memory green
    show screen atmosphere("green")
    show screen archive_overlay("02", "温室处方")
    show sotheby at witness_large
    with dissolve

    system "打开碎片 02：温室处方。"
    sotheby "你喝下了那杯药，然后问我：失忆有没有比较优雅的说法？"
    me "你怎么回答？"
    sotheby "我说，叫作大脑为了保护心脏而撒的谎。"
    guide "这份记录里有一段药剂配方被涂黑了。"
    $ add_clue("blackout-prescription", "涂黑配方", "处方里有一段被主动遮蔽。它可能与失忆的触发有关。")

    menu:
        "归档：保留药剂记录。":
            $ trust_sonetto += 1
            $ last_action = "归档：温室处方"
            $ add_clue("dose-truth", "剂量与真相", "苏芙比提醒：毒和药常常只是剂量不同。")
            sotheby "明智。毒和药常常只是剂量不同。"
            guide "归档完成。医疗字段恢复。"

        "销毁：我不想知道是谁给我下药。":
            $ erased_file = True
            $ last_action = "销毁：温室处方"
            $ add_clue("erased-prescription", "被烧掉的处方", "你销毁了追查药剂来源的关键字段。")
            sotheby "哎呀，烧掉处方不能让舌根忘掉苦味。"
            guide "销毁动作已记录。档案完整度下降。"

    return

label file_platform:

    $ opened_files.add("platform")
    $ archive_progress += 1
    $ last_action = "打开：末班车票"

    scene bg memory amber
    show screen atmosphere("amber")
    show screen archive_overlay("03", "末班车票")
    show taxi at witness_large
    with dissolve

    system "打开碎片 03：末班车票。"
    taxi "那天雨很大。你上车的时候没带伞，只攥着一张写满公式的纸。"
    me "车开去了哪里？"
    taxi "没有终点。你让我绕着城市开，直到所有路灯都像审讯室的灯。"
    guide "这张车票背面有一行字：不要相信十四行诗。"
    $ add_clue("ticket-warning", "车票警告", "末班车票背面写着：不要相信十四行诗。字迹属于你。")

    menu:
        "继续追问：这句话是谁写的？":
            $ last_action = "追问：车票警告"
            $ add_clue("own-handwriting", "稳定字迹", "警告由你亲手写下，字迹很稳，没有犹豫。")
            taxi "你的字。很稳，没有犹豫。"
            me "十四行诗，你有什么要解释的吗？"
            guide "有。但解释不等于真相，你现在需要的是证据。"

        "归档：暂时相信她。":
            $ trust_sonetto += 1
            $ last_action = "归档：末班车票"
            $ add_clue("conditional-trust", "有条件信任", "你选择暂时相信十四行诗，但不是放弃验证。")
            guide "谢谢。"
            me "不是相信你。只是相信我还没看完。"

    return

label file_sealed:

    $ opened_files.add("sealed")
    $ archive_progress += 1
    $ last_action = "打开：燃点证词"

    scene bg memory red
    show screen atmosphere("red")
    show screen archive_overlay("04", "燃点证词")
    show spark at witness_large
    with dissolve

    system "打开碎片 04：燃点证词。"
    spark "你要我点火。说只要档案室烧起来，所有人都会自由。"
    me "我不像会说这种话的人。"
    spark "失忆的人最爱这么讲。好像忘了，就能显得清白。"
    guide "这是高危碎片。处理它，你会更接近出口，也更接近事故现场。"
    $ add_clue("fire-request", "点火请求", "可燃点称你主动要求点火，希望档案室燃烧。")

    menu:
        "归档：火也是证词。":
            $ trust_sonetto += 1
            $ last_action = "归档：燃点证词"
            $ add_clue("fire-testimony", "火也是证词", "事故字段被保留。火不只代表毁灭，也代表有人试图暴露真相。")
            spark "哈，终于像点样子了。"
            guide "事故字段恢复。请深呼吸。"

        "销毁：我拒绝这份证词。":
            $ erased_file = True
            $ last_action = "销毁：燃点证词"
            $ add_clue("rejected-fire", "被拒绝的证词", "你拒绝事故现场证词。出口坐标开始偏移。")
            spark "胆小。"
            guide "销毁完成。出口会因此偏移。"

    return
