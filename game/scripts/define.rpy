##############################################################################
#Basic
define initial_screen_size_x = 3840
define initial_screen_size_y = 2160
define character_portrait_xsize = 2160
define character_portrait_ysize = 3840
define character_portrait_zoomscale = 1

##############################################################################
#Transition
define dissolve_1 = Dissolve(1.0)
define dissolve_1_5 = Dissolve(1.5)

###############################################################################
#Characters

define m = Character("")
define u = Character("???")
define magic = Character("法师")
define solider = Character("双刀使")
define girl = Character("女孩")
define suzu = Character("泉苏白")
define qing = Character("小晴")
define xia = Character("小霞")
define tu = Character("老涂")
define principal = Character("校长")
define xinxin = Character("夏江心")

###############################################################################
#Action
define rotate_left_center = (0.25, 0.8)
# transform fall_left:
#     anchor rotate_left_center
#     xoffset character_portrait_xsize*(rotate_left_center[0]-center_point[0])
#     yoffset character_portrait_ysize*(rotate_left_center[1]-center_point[1])
#     rotate_pad False
#     linear 0.2 rotate -90

define rotate_right_center = (0.7, 0.8)
# transform fall_right:
#     anchor rotate_left_center
#     xoffset character_portrait_xsize*(rotate_left_center[0]-center_point[0])
#     yoffset character_portrait_ysize*(rotate_left_center[1]-center_point[1])
#     rotate_pad False
#     linear 0.2 rotate 90



transform fadein_nonblock(t = 1.0):
    alpha 0.0
    parallel:
        linear t alpha 1.0 

transform fadeout_nonblock(t = 1.0):
    alpha 1.0
    parallel:
        linear t alpha 0.0 

transform move_to(x, y,t = 1.0):
    linear t xpos x ypos y

#total:durtion*2+0.3
transform rush_attack_right_to_left(from_xpos,to_xpos, duration=0.4):
    # linear 0.05 rotate -3
    linear duration xpos to_xpos
    linear 0.1 xpos to_xpos + 0.02
    linear 0.1 xpos to_xpos
    # linear 0.05 rotate 0
    linear duration xpos from_xpos

transform rush_attack_left_to_right(from_xpos,to_xpos, duration=0.4):
    linear duration xpos to_xpos
    linear 0.1 xpos to_xpos - 0.03
    linear 0.1 xpos to_xpos
    linear duration xpos from_xpos

transform random_shake:
    linear 0.03 xoffset 5 yoffset -3
    linear 0.03 xoffset -4 yoffset 3
    linear 0.03 xoffset 4 yoffset -2
    linear 0.03 xoffset -5 yoffset 2
    linear 0.03 xoffset 0 yoffset 0

transform jump_twice(x_offset = 1,y_offset = 10,t = 0.1):
    linear t xoffset x_offset yoffset y_offset
    linear t xoffset -x_offset yoffset -y_offset
    linear t xoffset -x_offset yoffset y_offset
    linear t xoffset x_offset yoffset -y_offset
    linear t/2 xoffset 0 yoffset 0

transform run:
    linear 0.2 xoffset 1 yoffset 10
    linear 0.2 xoffset -1 yoffset -10
    linear 0.2 xoffset -1 yoffset 10
    linear 0.2 xoffset 1 yoffset -10
    linear 0.1 xoffset 0 yoffset 0
    repeat

transform horizontally_out_right(t = 0.5,times = 1.5):
    linear t xoffset initial_screen_size_x*times
transform horizontally_out_left(t = 0.5,times = 1.5):
    linear t xoffset -initial_screen_size_x*times
transform vertically_out_down(t = 0.5,times = 1.5):
    linear t yoffset initial_screen_size_y*times
transform vertically_out_up(t = 0.5,times = 1.5):
    linear t yoffset -initial_screen_size_y*times
transform horizontally_in_right(t = 0.5,times = 1.5):
    xoffset initial_screen_size_x*times
    linear t xoffset 0
transform horizontally_in_left(t = 0.5,times = 1.5):
    xoffset -initial_screen_size_x*times
    linear t xoffset 0
transform vertically_in_down(t = 0.5,times = 1.5):
    yoffset initial_screen_size_y*times
    linear t yoffset 0
transform vertically_in_up(t = 0.5,times = 1.5):
    yoffset -initial_screen_size_y*times
    linear t yoffset 0

###############################################################################
#Pos
define dense_space = 0.15
define defalt_right_xpos = 1-(character_portrait_xsize/2)/initial_screen_size_x
define defalt_left_xpos = (character_portrait_xsize /2)/initial_screen_size_x
define defalt_half_body_ypos = 0.9

transform left_half_body:
    xpos defalt_left_xpos
    ypos defalt_half_body_ypos

transform right_half_body:
    xpos defalt_right_xpos
    ypos defalt_half_body_ypos

transform mid_half_body:
    xpos 0.5
    ypos defalt_half_body_ypos


transform dense_right_half_body_1(space = dense_space):
    xpos defalt_right_xpos+space
    ypos defalt_half_body_ypos

transform dense_right_half_body_2(space = dense_space):
    xpos defalt_right_xpos
    ypos defalt_half_body_ypos

transform dense_right_half_body_3(space = dense_space):
    xpos defalt_right_xpos-space
    ypos defalt_half_body_ypos

transform dense_left_half_body_1(space = dense_space):
    xpos defalt_left_xpos-space
    ypos defalt_half_body_ypos

transform dense_left_half_body_2(space = dense_space):
    xpos defalt_left_xpos
    ypos defalt_half_body_ypos

transform dense_left_half_body_3(space = dense_space):
    xpos defalt_left_xpos+space
    ypos defalt_half_body_ypos

transform move_to_dense_right_half_body_1(t = 1.0,space = dense_space):
    linear t xpos defalt_right_xpos+space    ypos defalt_half_body_ypos

transform move_to_dense_right_half_body_2(t = 1.0,space = dense_space):
    linear t xpos defalt_right_xpos    ypos defalt_half_body_ypos

transform move_to_dense_right_half_body_3(t = 1.0,space = dense_space):
    linear t xpos defalt_right_xpos-space    ypos defalt_half_body_ypos




transform background:
    xpos 0.5
    ypos 0.5

###############################################################################
#Image

###################configs
define character_idle = left_half_body
define center_point = (0.5,0.5)


###################  masks

define rotate_transition =Swing(delay=1.0, vertical=False, reverse=True, background='#000', flatten=True)

##############################################################################
#Character




image xinxin_image:
    get_character_image("xinxin")
    zoom character_portrait_zoomscale
    anchor center_point

image suzu_image:
    get_character_image("suzu")
    zoom character_portrait_zoomscale
    anchor center_point

image qing_image :
    get_character_image("qing")
    zoom character_portrait_zoomscale
    anchor center_point

image xia_image :
    get_character_image("xia")
    zoom character_portrait_zoomscale
    anchor center_point

image tu_image :
    get_character_image("tu")
    zoom character_portrait_zoomscale
    anchor center_point
##############################################################################
#Background
image classroom_image:
    "images/background/classroom_day.png"
    anchor center_point

image playground :
    "images/background/playground_day.png"
    anchor center_point

image white_image :
    "images/background/white.png"
    anchor center_point

###############################################################################
#CG

#转场CG
image CG_transition_1 :
    "images/CG/transition/transition_1.png"
    anchor center_point
#苏泉白CG1 
image CG_suzu_1 :
    "images/CG/suzu/CG_suzu_1.png"
    anchor center_point


#夏江心CG（version2，睁眼闭嘴）
image CG_xinxin_2 :
    "images/CG/xinxin/CG_xinxin_2.png"
    anchor center_point

#夏江心CG（version3，闭眼闭嘴）
image CG_xinxin_3 :
    "images/CG/xinxin/CG_xinxin_3.png"
    anchor center_point

image CG_xinxin_1 :
    "images/CG/xinxin/CG_xinxin_1.png"
    anchor center_point

image CG_xinxin_4 :
    "images/CG/xinxin/CG_xinxin_4.png"
    anchor center_point

image CG_xinxin_5 :
    "images/CG/xinxin/CG_xinxin_5.png"
    anchor center_point


################################################################################
#Music
define BGM_normal = "audio/BGM/BGM_normal.ogg"
define BGM_humorous = "audio/BGM/BGM_humorous.ogg"


#SE
define SE_noisy_crowd = "audio/SE/SE_noisy_crowd.ogg"
define SE_metal_friction = "audio/SE/SE_metal_friction.ogg"
define SE_claps = "audio/SE/SE_claps.ogg"
define SE_claps_faildown = "audio/SE/SE_claps_faildown.ogg"
define SE_xinxin_speech = "audio/SE/SE_xinxin_speech.ogg"
define SE_microphone_drop = "audio/SE/SE_microphone_drop.ogg"





