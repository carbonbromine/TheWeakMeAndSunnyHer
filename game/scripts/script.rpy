    #^(?!    )(?!label )(?!def )(?!\s*$).+
label start:
    $ _dismiss_pause = False
    jump s1
    return
label s1:
    # "【背景黑屏/立绘夏江心白色剪影（或者没有立绘），屏幕右半/BGM:无】"
    show black
    u "你啊，真的这样就可以吗？"
    m "谁……在说话？"
    "我的视线里一片漆黑，突如其来的女声让我吓了一跳。我不知道声音的主人是谁，但听起来有一丝熟悉。"
    # "【立绘出现泉苏白白色剪影，屏幕左半】"
    show xinxin_image at left_half_body
    with dissolve
    u "勇者。醒一醒。"
    "这次是另一个略有些冷淡，但还是有些熟悉的声音。"
    m "勇……者？"
    "我试着挪动了一下身体……好重！"
    # "【立绘跳动】"
    show xinxin_image at jump_twice
    $ renpy.pause(0.5,hard = True)
    u "是啊，勇者大人！你还要装死到什么时候？"
    "头顶感觉到一阵连续的冲击，伴随着铛铛铛的声音，似乎是其中一个女生在敲击我覆着铁甲的天灵盖。"
    "我想起来了，我是普罗塔格尼斯村村长的儿子。我们家族世代传承着开辟这片大陆的初代勇者之血，而作为家族的一员，我也自幼接受剑术和魔法的训练。"
    "我身边的两名女生，一名是从小在村里陪我习武的青梅，另一名则是我攻击系魔法教授的孙女。"
    "在我十七岁那年，魔王卷土重来，直指我们的村子。作为现役勇者的父亲牺牲在了掩护村民撤退的战斗中，而我则带着她们二人踏上了复仇之旅。"
    m "刚才……发生什么了？"
    "我的视线逐渐清晰，眨眨眼试图回想起自己是怎么落得现在这副处境的。"
    u "黑龙，扇形火。你扛住了。"
    "原来如此，有些冷淡的声音是队里的法师女孩。"
    # "【立绘跳动】"
    show xinxin_image at jump_twice
    $ renpy.pause(0.5,hard = True)
    u "是啊！我刚刚都觉得『这下完蛋了』，没想到你能举盾帮我们硬吃伤害！"
    "那么这个有些吵闹的声音便是我的双刀使青梅竹马。"
    magic "坦度很高。"
    solider "就是！一般人可接不下这一招！"
    "刚才那场战斗的记忆渐渐回到了脑子里，身体也稍微能自由活动。我支起身体，在周围的地面上找到因冲击力而飞走的剑盾。"
    m "黑龙呢？"
    magic "走了。它以为我们死了。"
    solider "正常来说都是会死的吧……呜哇，真是想起来都后怕。"
    m "嗯。那招扇形火，威力很大，但是发射时会有很大的硬直，是我们攻击的好机会。下次战斗时我负责骗它出这招，你们趁机输出。"
    magic "收到。"
    solider "包在我身上！"
    m "走吧，讨伐黑龙复仇战！"
    # "【背景、立绘消失旋转渐变/背景切换教室/BGM无】"

    $ white_image_transition(nextCG = "classroom_image")

    m "——做了这样的梦。"

    # "【立绘出现泉苏白，普通，屏幕正中】"
    $ set_character("suzu",expression = Expression.DEFAULT)
    show suzu_image at mid_half_body 
    with dissolve
    girl "所以呢？"
    m "这还不够明白吗？"
    girl "关于你梦的情节我已经完全理解了。但我不知道你为什么要把暑假第一天做的梦说给我听。"
    "后座（邻座？）的双马尾女生头也不抬，一味地盯着桌上摊开的小说。"
    # "【CG切入泉苏白1，淡入/BGM日常】"
    show CG_suzu_1 at background
    with dissolve_1
    hide classroom_image
    hide suzu_image
    play music BGM_normal fadein 1.0
    "女生名叫泉苏白，和我一样就读于丹夕中学高一……现在是高二3班。"
    "她和我一样都是在班上没有朋友的人，和我一样座位都在教室靠窗的角落，和我一样有事没事会找本闲书看看——虽然不是一类书。"
    "很可惜吧，我也这么觉得。明明脸蛋长得小巧精致，不过是在男生还是女生中间都会很受欢迎，可她本人比起交友，更喜欢读她的那些小说"
    "不过除此之外我对她也没什么了解。她不是那种喜欢分享自己的人，我也不是那种喜欢到处打探的家伙。"
    m "就是说，我觉得这个梦是一种启示，在告诉我这个暑假有比写作业更重要的事做。"
    suzu "是什么？"
    m "是……练习剑术和魔法？"
    suzu "……"
    m "缔结和伙伴的羁绊？"
    suzu "……"
    m "救援黑龙……"
    "看来糊弄不过去，我不得不乖乖坦白自己两个月在『怪物〇人』里泡了400个小时的事。"
    m "……所以事已至此，能不能随便找两科暑假作业给我抄抄？一点点就好，拜托！"
    suzu "数理化好抄一点。"
    "泉苏白从包里摸出三大本试卷，还是头也不抬地放到了桌上。"
    m "多谢苏白大人！"
    # "【CG切出横向切出（表现男主转头回去抄作业）/背景切换黑屏/立绘无/BGM淡出】"
    hide CG_suzu_1
    with easeoutleft
    stop music fadeout 1.0
    "对我后桌感恩戴德的话可以日后再说，眼下还是赶紧抄作业来得重要。"
    "离早操还有一个半小时，每科狂抄30分钟，再故意写错几题……"
    "真不知道化学作业为什么要写那么多字，明明是理科。"
    "多抄一点数学吧，主科作业毕竟留得比较多……"
    # "【背景切换纵向切入（表现男主抬头）/背景切换教室/立绘无/BGM无/SE嘈杂人声】"
    show classroom_image at background
    with easeintop
    play sound SE_noisy_crowd
    m "就到这吧。"
    "一个半小时能抄的量对于暑假作业来说当然是九牛一毛，但对于素行不良的问题学生来说已经很可观了。"
    "抬起头时，教室里已经坐满了人，叽叽喳喳的议论声不绝于耳。"
    "真是让人讨厌的熟悉感，我宁愿听真的鸟叽叽喳喳。但本着人类与生俱来的好奇心，我还是不自觉地把注意力放到了周遭的谈话上。"
    # "【立绘出现从左到右为小霞+小晴+老涂（此后顺序一致）（黑色剪影？毕竟没有正式出场），左右均匀分布/BGM幽默搞笑】"
    show xia_image at left_half_body
    show qing_image at mid_half_body
    show tu_image at right_half_body
    with dissolve
    play music BGM_humorous fadein 1.0
    qing "你这家伙，是不是瘦了？"
    tu "哪有？体重没变啊。"
    qing "啊！偷偷健身了吧，感觉结实多了。"
    tu "那可能有一点吧……"
    # "【立绘跳动】"
    show qing_image at jump_twice
    $ renpy.pause(0.5,hard = True)
    qing "我就说嘛，小霞也这么觉得吧？"
    xia "没兴趣。"

    # "【立绘震动】"
    show tu_image at random_shake
    $ renpy.pause(0.5,hard = True)
    tu "（大受打击）"
    qing "那小霞有什么有意思的事？"
    xia "也不是有意思，我只是在想，你们今天看到过新生吗？"
    qing "好像没有诶，老涂呢？"
    tu "也没有，但你们看到新生都能认出来吗？"
    xia "能啊，那副对高中生活盲目憧憬的样子，一点磨损都没有的新校服，一眼就能认出来。"
    tu "我还真没注意到，大概是今年报到推迟了吧。"
    qing "大概吧，一会开学典礼就知道了。"
    "后半段的对话倒还是有点营养。新生吗？我为了抄作业一大清早就到了学校，别说新生了，连活人都没看见一个……"
    suzu "……"
    "身后突然传来一阵莫名的威压气息。难道……是读心术吗？"
    "对不起……美丽善良慈爱包容慷慨伟大的泉苏白大人理应除外。"
    
    # "【一切切出】"
    # "【转场CG切入】"
    # "【转场CG切出】"
    # "【背景切入操场/BGM日常】"
    stop music fadeout 1.0
    $ CGTransition("CG_transition_1","playground")
    play music BGM_normal fadein 1.0

    "开学典礼的时间。"
    "在操场上列队的确实只有两个年级的七个班级——高三四个班，高二三个班。我们高一时原本列队的地方空无一人。"
    "操场上比去年少了三分之一的人，显得空空荡荡。"
    # "【SE嘈杂人声】"
    play sound SE_noisy_crowd fadein 1.0
    "自然的，学生中也议论纷纷，操场上弥漫着窸窸簌簌的窃窃私语声。"
    # "【立绘出现小霞+小晴+老涂，左右均匀分布】"
    show xia_image at left_half_body
    show qing_image at mid_half_body
    show tu_image at right_half_body
    with dissolve
    qing "喂，老涂，真的没有新生啊。"
    tu "大概也就是推迟报到吧。"
    qing "不会真的干脆就没有新生了吧。"
    tu "怎么可能呢，想多了吧。"
    qing "你在看什么呢小霞？"
    xia "主席台上的，是夏江心吧。"
    qing "是她哦，很显眼嘛。"
    xia "学生会长大人，今天也很可爱啊…"
    qing "还没当上就是了，但我懂…"
    m "真吵啊，还不得消停……"
    # "【立绘移动三人组至屏幕右侧，密集/立绘出现泉苏白，犯困，屏幕左侧】"
    show xia_image at move_to_dense_right_half_body_3
    show qing_image at move_to_dense_right_half_body_2
    show tu_image at move_to_dense_right_half_body_1
    $ renpy.pause(1.0,hard = True)
    $ set_character("suzu",expression = Expression.SLEEPY)
    show suzu_image at dense_left_half_body_1
    show suzu_image at horizontally_in_left(1.0,0.5)
    $ renpy.pause(1.0,hard = True)
    suzu "……"
    "和我并列站着的泉苏白半眯着眼，双马尾柔顺地垂在胸前，一副半睡半醒的样子。还是一如既往见缝插针地偷懒。"
    # "【SE扩音器金属摩擦声（就是那个指甲刮黑板一样的声音）/BGM淡出】"
    play sound SE_metal_friction
    stop music fadeout 1.0
    "————"
    # "【音响声效】"
    principal "请肃静——"
    "苍老的声音透过扩音器传来，胡子花白的老校长西装革履，站在主席台上。"
    # "【音响声效】"
    principal "我理解各位的疑惑，我们很快会就这件事作说明。让我们有请学生代表致辞。"
    # "【SE鼓掌】"
    play sound SE_claps fadein 2.0 loop
    "例行公事一般的掌声响起，感觉大多数人都对接下来的『说明』翘首以待。"
    # "【切入这句2秒鼓掌SE淡出（实现不了就随这句淡出）】"
    $ ui.timer(2.0, action=Function(renpy.music.stop, channel="sound",fadeout = 3.0))
    "既然需要‘说明’，想来不是单纯推迟新生报到之类简单的事端。即使掌声停息后大家安静了下来，周遭的空气也明显地变得不安起来。"
    "压过这不安气氛的，则是主席台上明亮的声音。"
    # "【CG切入夏江心1（Version1），淡入】"
    show CG_xinxin_1 at background
    with dissolve_1
    hide playground
    hide suzu_image 
    hide xia_image
    hide qing_image
    hide tu_image
    # "【音响声效】"
    xinxin "亲爱的同学们，敬爱的老师们，大家早上好！我是高二1班的夏江心。"
    # "【音响声效】"
    xinxin "很荣幸今天能作为学生代表在开学典礼上致辞。盛夏还未退却，我们又再次相逢……"
    # "【（SE夏江心继续念稿，需要的话我就写个发言稿）】"
    play sound SE_xinxin_speech
    "夏江心，现高二1班的班长，也基本是预定了下届学生会长的位置。平日里总是甩着活泼的侧马尾，摆着平易近人的亲切样子。"
    "这个年级里大概只有两种人吧夏江心的朋友，和没有朋友的人。"
    "不过作为年级的绝对中心，虽然普通朋友一大堆，却也没有男生敢真的对她出手。"
    "哼，要真想追她也请自便吧，这大小姐可不是看上去那么好对付。"
    # "【SE停（如果提前播放完了应当已停，不循环）】"
    stop sound
    xinxin "……在这新的学期里，我们将不光以成绩进步为目标，而是追求德、智、体、美、劳全面发展。"
    xinxin "不仅要成为一名优秀的学生，也要作为一个人身心健全地成长……"
    # "【画面切分左半CG（夏江心1），右半背景（操场）/（SE夏江心继续念稿，同前，看需求）】"
    show playground at background
    show playground behind CG_xinxin_1
    show CG_xinxin_1 at move_to(0.0,0.5)
    show playground at move_to(1.0,0.5)
    $ renpy.pause(0.5,hard = True)
    "虽然多半并非她本意，但这致辞的废话也真是多啊。而且这内容也只是挑好听的说……"
    "如果一个人被规定要成长成什么样子，那他多半心理也健全不起来了。只可惜这社会上有的是这样的家长和老师。"
    "这样的倒霉蛋别说健全成长，不得精神疾病就不错了。"
    # "【立绘出现小霞+小晴+老涂，集中在右半背景处】"
    show xia_image at dense_right_half_body_3 
    show qing_image at dense_right_half_body_2
    show tu_image at dense_right_half_body_1
    with dissolve
    xia "学生会长大人……我会努力的……"
    "……那边的笨蛋三人组大概是什么都没在想，直勾勾地盯着台上的夏学生会长（未来式），发着花痴。"
    # "【SE停（机制同上）/右半画面切出，回到CG夏江心1】"
    stop sound
    show CG_xinxin_1 at move_to(0.5,0.5)
    show xia_image at horizontally_out_right(3)
    show qing_image at horizontally_out_right(3)
    show tu_image at horizontally_out_right(3)
    show playground at horizontally_out_right(3)
    $ renpy.pause(1.0,hard = True)
    hide xia_image
    hide qing_image
    hide tu_image
    hide playground
    
    xinxin "……相信大家也发现了，我们今年开学典礼的队伍里，缺少了一年级新生的身影，至于其缘由就由我来代校方向各位传达。"
    xinxin "这对于校方而言也是一个艰难的决定，但由于生源不足与资金短缺的问题，丹夕中学将暂停接收新生，并于本学期末结束运营。"
    # "【画面切分左半CG（夏江心1（version2，睁眼闭嘴）），右半背景（操场）/立绘出现小霞+小晴+老涂，集中在右半背景处/SE:嘈杂人声】"
    show CG_xinxin_2 at background 
    with dissolve
    show playground at background
    show playground behind CG_xinxin_2
    hide CG_xinxin_1
    show CG_xinxin_2 at move_to(0.0,0.5)
    show playground at move_to(1.0,0.5)
    $ renpy.pause(1.0,hard = True)
    show xia_image at dense_right_half_body_3
    show qing_image at dense_right_half_body_2
    show tu_image at dense_right_half_body_1
    with dissolve
    hide CG_xinxin_1
    $ renpy.pause(0.5,hard = True)
    # "【立绘震动】"
    show qing_image at random_shake
    $ renpy.pause(0.5,hard = True)
    qing "什么？！"
    tu "什么意思……是废校吗？"
    qing "是啊，坏了，被你说中了啊老涂，死乌鸦嘴。"
    tu "怪我吗？"
    qing "小霞…你听到了吗？"
    xia "小夏…小江…小心心……啊，真可爱。"
    # "【立绘横向撞击小霞】"
    show qing_image at rush_attack_right_to_left(defalt_right_xpos,defalt_right_xpos-dense_space +0.1,0.3)
    $renpy.pause(0.8,hard = True)
    qing "小霞!{w=0.3}{nw}"

    
    # "【立绘跳动】"
    show xia_image at jump_twice
    $ renpy.pause(0.5,hard = True)

    xia "疼！怎么了？"
    qing "我们学校要关了，等到这学期结束。"
    xia "你是说…这学期之后就见不到学生会长大人了？"
    
    # "【立绘跳动】"
    show qing_image at jump_twice
    $ renpy.pause(0.5,hard = True)
    qing "都说了还没当上啊，但是是这个意思！"
    xia "怎么会这样…"
    "还真是个重磅炸弹。想必这帮开学第一天久违地早起，迷迷糊糊听着演讲的学生们一下子都清醒过来了。"
    # "【右半画面切出，回到CG夏江心1（version3，闭眼闭嘴）】"
    show CG_xinxin_3 at background
    with Dissolve(1.0)
    hide CG_xinxin_2
    hide qing_image
    hide tu_image
    hide xia_image
    hide playground
    
    "学生们吵吵嚷嚷的时候，主席台上的粉发双马尾也像是有意留出空档让大家发泄心情一样，莫名沉默了下来。"
    "但定睛一看，她闭着眼睛，像是在酝酿着什么。"
    # "【CG切换，夏江心1（version1）】"
    show CG_xinxin_1 at background
    hide CG_xinxin_3
    xinxin "各位！！！"
    # "【人声SE停/CG切换夏江心1（version4，扔稿子）】"
    show CG_xinxin_4 at background 
    with dissolve
    $ renpy.pause(0.5,hard = True)
    hide CG_xinxin_1
    "夏江心站直身体，哗啦一下扔掉了讲稿，白纸在主席台上飞散，像是鸽群在她身边起舞。"
    "整个学校的人都像是被这架势震住了，一瞬间安静了下来，等着主席台上的夏江心开口。"
    # "【CG切换夏江心1（version5，抬手没有稿子）】"
    show CG_xinxin_5 at background
    show CG_xinxin_5 behind CG_xinxin_4
    with None
    hide CG_xinxin_4
    with dissolve
    $ renpy.pause(0.5,hard = True)
    xinxin "各位！我不愿意接受这样的结果！我在丹夕高中虽然也只过了这短短一年，但我对这所学校，尤其是我的朋友们产生的感情是切切实实的！"
    xinxin "废校的结果是校方的运营不力，为什么我们要用自己的感情为校方的无能买单！我在此要求校方撤回废校的决定……啊！"
    # "【CG淡出/场景操场/立绘夏江心，慌张（或者这里可以用SD绘表现老师追夏江心？看需求）】"
    window hide
    scene playground at background
    with pushup
    window show
    $ set_character("xinxin",expression = Expression.FLUSTERED)
    show xinxin_image at dense_right_half_body_3
    with dissolve
    "呆若木鸡地在原地听了这场起义演说二十秒的副校长和教导主任终于回过神来，想要制止叛逆的学生会长（未来式）。"
    "但夏江心就这么抓起麦克风跳下了主席台，冲向听众们。"
    # "【立绘持续跳动（表现奔跑）】"
    xinxin "……同学们，你们也应当联合起来！呼……反对学校无理的决定，尽我们所能……哈啊……保住我们的学校！……啊！"
    # "【SE扩音器闷响（就是麦克风摔到地上的声音）】"
    show xinxin_image at dense_left_half_body_3
    with MoveTransition(0.2, enter=dense_left_half_body_3, enter_time_warp=_warper.linear)
    hide xinxin_image
    # show xinxin_image at fall_left
    $ set_character("xinxin",expression = Expression.SURPRISE)
    show expression rotate_around_point("xinxin_image",
                                        defalt_left_xpos + dense_space,
                                        defalt_half_body_ypos,
                                        defalt_left_xpos + dense_space +(rotate_left_center[0]-center_point[0])*(character_portrait_xsize/initial_screen_size_x),
                                        defalt_half_body_ypos+(rotate_left_center[1]-center_point[1])*(character_portrait_ysize/initial_screen_size_y),
                                        initial_speed = 0.5,
                                        speed_up_rate = 2,
                                        x_speed = -(defalt_right_xpos-defalt_left_xpos-2*dense_space)*5*0.5,  #水平速度减少一部分
                                        duration = 0.5,
                                        y_speed = 0.1
                                        ) as xinxin_fall
    $ renpy.pause(0.5,hard = True)
    hide xinxin_fall
    "麦克风架磕到地面上，绊住了试图逃离追捕的夏江心。她一个踉跄，向前扑倒在地，麦克风也摔在地上，向全校广播出咚的一声。"
    "在逃主唱，三角初……不对，夏江心，被逮捕归案。"
    "副校长和教导主任架着她一瘸一拐地离开了。这跤摔得不轻，想来是要带她去医务室吧，至于惩处什么的应当是日后再议。"
    # "【立绘切换夏江心淡出/小霞+小晴+老涂切入，左右均匀分布】"
    
    show xia_image at left_half_body
    show qing_image at mid_half_body
    show tu_image at right_half_body
    with dissolve
    show xia_image at jump_twice
    xia "小夏！小江！小心心！！这跤摔得，没事吧……"
    qing "小霞还真是喜欢她呢。"
    xia "那当然，多么可爱！多么耀眼！每天能见到她，上学都变成享受了。"
    qing "啊哈哈……那她说的事呢？反对废校什么的。"
    xia "当然同意！我的女神大人说什么就是什么！小晴难道要反对吗？"
    qing "怎么说呢，事出这么突然，我也不知道要怎么办。老涂呢？"
    tu "很难决定吧……我也得问问别人。"
    # "【立绘移动三人集中到画面右侧】"
    show xia_image at move_to_dense_right_half_body_3
    show qing_image at move_to_dense_right_half_body_2
    show tu_image at move_to_dense_right_half_body_1
    "我就知道，一帮乌合之众。自己没有一点主见，全在等着看别人脸色。"
    "就算嘴上说着喜欢夏江心，直到现在也没有一个人去帮她的忙，或者站出来公开配合她反对校方。"
    "这些人际关系就是这样，只有说得好听。"
    # "【立绘出现泉苏白，普通，切入】"
    $ set_character("suzu",expression = Expression.DEFAULT)
    show suzu_image at left_half_body
    with easeinleft
    suzu "雁。你呢？"
    m "你这家伙，还真是在绝妙的时机睡醒了。"
    suzu "嗯。所以你帮忙吗？"
    m "我……唉，至少一会下课去医务室看看吧。"
    # "【立绘轻微跳动】"
    show suzu_image at jump_twice(y_offset = 5)
    $ renpy.pause(0.5,hard = True)
    suzu "嗯。"
    "泉苏白点着头，不知道是赞许还是单纯的明白，这家伙还是一如既往地捉摸不透。"
