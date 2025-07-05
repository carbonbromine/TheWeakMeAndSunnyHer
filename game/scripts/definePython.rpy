init python:
    import math
    import functools
    from renpy.display.layout import DynamicDisplayable
    from renpy.display import render
    from enum import Enum
    from typing import List

############################################################################################################
########################configs
########transition
    class DissolveMaskType(str, Enum):
        """
        定义图像遮罩转场类型的字符串枚举。
        每个枚举值是一个灰度遮罩图的路径，适用于 ImageDissolve。
        Args:
        BLINDS_VERTICAL
        竖向百叶窗遮罩，图像逐条竖线地显现或消失

        BLINDS_HORIZONTAL横向百叶窗遮罩

        INTERLEAVED_HORIZONTAL
        横向交错百叶窗遮罩

        INTERLEAVED_VERTICAL
        竖向交错百叶窗遮罩

        SPIRA
        螺旋型遮罩

        Z_DISSOLVE
        Z 字形遮罩，模拟汉字笔画顺序溶解
        """

        BLINDS_VERTICAL = "images/mask/blinds_mask_vertical.png"

        BLINDS_HORIZONTAL = "images/mask/blinds_mask_horizontal.png"

        INTERLEAVED_HORIZONTAL = "images/mask/interleaved_blinds_mask_horizontal.png"

        INTERLEAVED_VERTICAL = "images/mask/interleaved_blinds_mask_vertical.png"

        SPIRA = "images/mask/spira_mask.png"

        Z_DISSOLVE = "images/mask/z_dissolve_mask.png"

########characters
    character_states = {
        "xia": {"pose": "default", "outfit": "uniform", "expression": "default"},
        "qing": {"pose": "default", "outfit": "uniform", "expression": "default"},
        "xinxin": {"pose": "default", "outfit": "uniform", "expression": "default"},
        "suzu": {"pose": "default", "outfit": "uniform", "expression": "default"},
        "tu": {"pose": "default", "outfit": "uniform", "expression": "default"},
    }

    class Pose(str, Enum):
        DEFAULT = "default"

    class Outfit(str, Enum):
        UNIFORM = "uniform"
        DEFAULT = "uniform"

    class Expression(str, Enum):
        """
            角色表情枚举类
            Args:
            - DEFAULT:常态默认表情

            - SMILE:微笑表情
                    持有者:xinxin,suzu
            - ANGRY:生气表情
                    持有者:xinxin,suzu    
            - SERIOUS:严肃表情
                    持有者:xinxin
            - HAPPY:开心表情
                    持有者:xinxin,suzu  
            - SHY:  害羞表情
                    持有者:xinxin,suzu
            - SURPRISE:惊讶表情
                    持有者:xinxin
            - EXCITING:激动表情
                    持有者:xinxin
            - DISGUSTING:嫌弃表情
                    持有者:xinxin
            - CONFUSION:困惑表情
                    持有者:xinxin
            - SLEEPY:困倦表情
                    持有者:suzu  
            - EXPRESSIONLESS:无语表情
                    持有者:suzu  
            - SAD:  伤心表情
                    持有者:suzu
            - SPEECHLESS:无语表情
                    持有者:suzu
            - FLUSTERED:慌张表情
                    持有者:xinxin
        """
        SMILE = "smile"  
        ANGRY = "angry"
        SERIOUS = "serious"
        HAPPY = "happy"
        SHY = "shy"
        SURPRISE = "surprise"
        EXCITING = "exciting"
        DISGUSTING = "disgusting"
        CONFUSION = "confusion"
        SLEEPY = "sleepy"
        EXPRESSIONLESS = "expressionless"
        SAD = "sad"
        SPEECHLESS = "speechless"
        DEFAULT = "default"
        FLUSTERED = "flustered"
########environment
    class DayTime(str, Enum):
        DAY = "day"
        AFTERNOON = "afternoon"
        NIGHT = "night"
    day_time = DayTime.DAY

############################################################################################################
########################Functions
    class RotateAroundPoint(DynamicDisplayable):
        def __init__(self, image_name, start_x, start_y, rotate_x, rotate_y,
                    duration=0.5, dirction=-1, rounds=0.25,
                    initial_speed=0.25, speed_up_rate=2,
                    x_speed=0, y_speed=0, radius_shrink_rate=0.0):

            super(RotateAroundPoint, self).__init__(self.render_function)

            self.image_name = image_name
            self.start_x = start_x
            self.start_y = start_y
            self.rotate_x = rotate_x
            self.rotate_y = rotate_y
            self.duration = duration
            self.dirction = -1 if dirction != 1 else 1
            self.rounds = rounds
            self.initial_speed = initial_speed
            self.speed_up_rate = speed_up_rate
            self.x_speed = x_speed
            self.y_speed = y_speed
            self.radius_shrink_rate = radius_shrink_rate

            dx = start_x - rotate_x
            dy = start_y - rotate_y
            self.initial_radius = math.hypot(dx, dy)
            self.initial_angle = math.atan2(dy, dx)

        def render_function(self, st, at):
            progress = min(st / self.duration, 1.0)

            if progress >= 1.0:
                return Null(width=1, height=1), 1.0

            angle = self.initial_angle + (progress ** self.speed_up_rate + self.initial_speed * progress) * \
                    self.rounds * 2 * math.pi * self.dirction / (1 + self.initial_speed)

            # 支持半径收缩
            radius = self.initial_radius * (1.0 - self.radius_shrink_rate * progress)

            x = self.rotate_x + math.cos(angle) * radius + self.x_speed * progress
            y = self.rotate_y + math.sin(angle) * radius + self.y_speed * progress

            rotate_angle = (angle - self.initial_angle) * 180 / math.pi

            return Transform(
                child=self.image_name,
                xpos=x, ypos=y,
                rotate=rotate_angle,
            ), 0.01

    def rotate_around_point(image_name, start_x, start_y, rotate_x, rotate_y, **kwargs):
        return RotateAroundPoint(image_name, start_x, start_y, rotate_x, rotate_y, **kwargs)

    def CGTransition(CG,NextImage,pause_time = 2.0):
        _window_hide()
        renpy.show(CG,at_list=[background,horizontally_in_left])
        renpy.pause(pause_time,hard = True)
        renpy.scene()
        renpy.show(NextImage,at_list=[background])
        renpy.show(CG,at_list=[background,horizontally_out_right])
        renpy.pause(0.6,hard = True)
        _window_show()

    
    
    def get_character_image(image_name):
        state = character_states.get(image_name,{})
        pose = state.get("pose",Pose.DEFAULT)
        outfit = state.get("outfit",Outfit.DEFAULT)
        expression = state.get("expression",Expression.DEFAULT)

        return f"images/character/{image_name}/{image_name}_{pose}_{outfit}_{expression}.png"
    
    def set_character(name, pose=None, outfit=None, expression=None, persistence = False):
        if name not in character_states:
            character_states[name] = {}

        if pose:
            character_states[name]["pose"] = pose
        if outfit:
            character_states[name]["outfit"] = outfit
        if expression:
            character_states[name]["expression"] = expression

    #############################################
    ########转场

    def white_image_transition(nextCG,transition_1 = dissolve_1,transition_2 = dissolve_1,hold_time = 0.2,at_list_1 = [background],at_list_2=[background]):
        """
        白屏转场
        Args:
        nextCG:下一个场景
        transition_1:白屏出现方式(transition类)
        transition_1:白屏消失方式(transition类)
        hold_time:白屏停留时间
        """
        _window_hide()
        renpy.show("white_image",at_list = at_list_1)
        renpy.with_statement(transition_1)
        renpy.scene()
        renpy.show("white_image",at_list = at_list_1)
        renpy.pause(hold_time,hard = True)
        renpy.show(nextCG,at_list=at_list_2,behind = ["white_image"])
        renpy.with_statement(None)
        renpy.hide("white_image")
        renpy.with_statement(transition_2)
        _window_show()
    
    def image_dissolve_transition(
        nextCG,
        transition_image,
        time = 1.0,
        at_list=[background],
        ramplen=32,
        reverse=False,
        time_warp=None,
        mipmap=True
    ):
        """
        使用自定义遮罩图片进行图像溶解转场。

        参数：
            nextCG (str): 要显示的图像标签（tag）
            transition_image (str): 灰度遮罩图的路径，用于控制溶解形状与顺序。
            time (float): 转场动画的持续时间（秒）。
            at_list (list): 图像显示时的变换列表
            ramplen (int): 遮罩图中灰度渐变的步长（值越大，溶解越柔和）。
            reverse (bool): 是否反转溶解过程（False为白->灰）。
            time_warp (function): 自定义时间变换函数，例如 `time_warp = _warper.easein`。
            mipmap (bool): 是否使用多级纹理贴图

        效果：
            清空当前场景，使用给定遮罩图从当前画面溶解至指定 nextCG 图像。
        """
        _window_hide()
        renpy.scene()

        renpy.show(nextCG, at_list=at_list)
        renpy.with_statement(
            ImageDissolve(
                transition_image,
                time,
                ramplen=ramplen,
                reverse=reverse,
                time_warp=time_warp,
                mipmap=mipmap
            )
        )
        _window_show()

        
