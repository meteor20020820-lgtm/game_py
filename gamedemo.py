from ast import Del
from asyncio import events
from calendar import c
from distutils.spawn import spawn
from distutils.util import change_root
from enum import Flag
from hashlib import new
from multiprocessing.spawn import spawn_main
from selectors import EVENT_WRITE
from tkinter import CENTER, EventType
from turtle import screensize
import pygame , sys, random, button
pygame.mixer.pre_init()
pygame.init()
#-------------------------------------------TẠM DỪNG--------------------------------------------
def pause():
    paused = True
    while paused:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_u:
                    paused = False
    pygame.display.update()
    fps.tick(60)
#-----------------------------------------------MÀN HÌNH-----------------------------------------------------------
def game_over():
    screen.blit(over,over_rect)
    screen.blit(br,br_rect)
def draw_hinhnen():
    screen.blit(hinhnen,(hinhnen_x_pos, 0))
    screen.blit(hinhnen,(hinhnen_x_pos + 960, 0))
    
def game_start():
    screen.blit(face, face_rect)
    three = pygame.image.load('image/3.png')
    three_rect = three.get_rect(center = (700, 500))
    screen.blit(three, three_rect)
    three_face = font_guide.render(": Guide play", True, (255,255,255))
    three_face_rect = three_face.get_rect(center = (830,500))
    screen.blit(three_face, three_face_rect)
def game_guide():
    #-------vật phẩm----------
    bat_tu_rect = bat_tu.get_rect(center = (50,50))
    screen.blit(bat_tu, bat_tu_rect)
    heart_rect = heart.get_rect(center = (50, 150))
    screen.blit(heart, heart_rect)
    point_rect = point.get_rect(center = (50, 250))
    screen.blit(point,point_rect)
    power_rect = power.get_rect(center = (50, 350))
    screen.blit(power, power_rect)
    laze_rect = laze.get_rect(center = (50, 430))
    screen.blit(laze, laze_rect)
    gun_rect = sung.get_rect(center = (50, 520))
    screen.blit(sung, gun_rect)
    #-------------vật cản-------------
    spacehip_rect = br1.get_rect(center = (400, 50))
    screen.blit(br1, spacehip_rect)
    meteor_rect = meteor.get_rect(center = (400 , 200))
    screen.blit(meteor, meteor_rect)
    maybay_rect = maybay.get_rect(center = (400, 350))
    screen.blit(maybay, maybay_rect)
    lazeboss2_rect = lazeboss2.get_rect(center = (400, 500))
    screen.blit(lazeboss2, lazeboss2_rect)
    guideboss2 = pygame.image.load('image/boss2 (2).png')
    guideboss2_rect = guideboss2.get_rect(center = (700, 100))
    screen.blit(guideboss2, guideboss2_rect)
    warningguide = pygame.image.load('image/w_g.png')
    warningguide_rect = warningguide.get_rect(center = (700,300))
    screen.blit(warningguide, warningguide_rect)
    #-----------font---------------
    point_face = font_guide.render(": Point", True, (255,255,255))
    point_face_rect = point_face.get_rect(center = (110,250))
    screen.blit(point_face, point_face_rect)
    bat_tu_face =  font_guide.render(": Shied", True, (255,255,255))
    bat_tu_face_rect = bat_tu_face.get_rect(center = (110, 50))
    screen.blit(bat_tu_face, bat_tu_face_rect)
    heart_face = font_guide.render(": Life", True, (255,255,255))
    heart_face_rect = heart_face.get_rect(center= (110, 150))
    screen.blit(heart_face, heart_face_rect)
    power_face = font_guide.render(": Power", True, (255,255,255))
    power_face_rect = power_face.get_rect(center = (120, 350))
    screen.blit(power_face, power_face_rect)
    laze_face = font_guide.render(": Laser of Bird", True, (255, 255, 255))
    laze_face_rect = laze_face.get_rect(center = (170, 430))
    screen.blit(laze_face, laze_face_rect)
    spaceship_face = font_guide.render(": Spaceship", True,(255,255,255))
    spaceship_face_rect = spaceship_face.get_rect(center = (490, 50))
    screen.blit(spaceship_face, spaceship_face_rect)
    meteor_face = font_guide.render(": Meteos", True, (255,255,255))
    meteor_face_rect = meteor_face.get_rect(center = (510, 200))
    screen.blit(meteor_face, meteor_face_rect)
    maybay_face = font_guide.render(": Aircraft", True, (255,255,255))
    maybay_face_rect = maybay_face.get_rect(center = (510, 350))
    screen.blit(maybay_face, maybay_face_rect)
    lazeboss2_face = font_guide.render(": Laser of Boss", True, (255,255,255))
    lazeboss2_face_rect = lazeboss2_face.get_rect(center = (520,500))
    screen.blit(lazeboss2_face, lazeboss2_face_rect)
    boss_face = font_guide.render(": BOSS", True, (255,255,255))
    boss_face_rect = boss_face.get_rect(center = (800, 100))
    screen.blit(boss_face, boss_face_rect)
    warning_face = font_guide.render(": Warning", True, (255,255,255))
    warning_face_rect =  warning_face.get_rect(center = (800, 300))
    screen.blit(warning_face, warning_face_rect)
    gun_face = font_guide.render(" :Gun laser", True, (255,255,255))
    gun_face_rect = gun_face.get_rect(center = (170, 500))
    screen.blit(gun_face, gun_face_rect)
def cachchoi():
    #space------------
    phimspace = pygame.image.load('image/spacephim.png')
    phimspace_rect = phimspace.get_rect(center = (450,150))
    screen.blit(phimspace, phimspace_rect)
    space_face = font_guide.render(": Jump", True, (255,255,255))
    space_face_rect = space_face.get_rect(center = (650,150))
    screen.blit(space_face,space_face_rect)
    #left-------------
    left = pygame.image.load('image/left.png')
    left_rect = left.get_rect(center = (200, 300))
    screen.blit(left, left_rect)
    left_face = font_guide.render(": Left", True, (255,255,255))
    left_face_rect = left_face.get_rect(center = (300, 300))
    screen.blit(left_face, left_face_rect)
    #right--------------
    right = pygame.image.load('image/right.png')
    right_rect = right.get_rect(center = (650, 300))
    screen.blit(right,right_rect)
    right_face = font_guide.render(": Right", True, (255,255,255))
    right_face_rect = right_face.get_rect(center = (750, 300))
    screen.blit(right_face, right_face_rect)
    #1----------------
    one = pygame.image.load('image/1.png')
    one_rect = one.get_rect(center = (70,500))
    screen.blit(one, one_rect)
    one_face = font_guide.render(": Play/Replay", True,(255,255,255))
    one_face_rect = one_face.get_rect(center = (200, 500))
    screen.blit(one_face, one_face_rect)
    #2-----------------
    two = pygame.image.load('image/2.png')
    two_rect = two.get_rect(center = (400, 500))
    screen.blit(two, two_rect)
    two_face = font_guide.render(": Items", True, (255,255,255))
    two_face_rect = two_face.get_rect(center = (500, 500))
    screen.blit(two_face, two_face_rect)
    #3-------------------
    three = pygame.image.load('image/3.png')
    three_rect = three.get_rect(center = (700, 500))
    screen.blit(three, three_rect)
    three_face = font_guide.render(": Guide play", True, (255,255,255))
    three_face_rect = three_face.get_rect(center = (830,500))
    screen.blit(three_face, three_face_rect)
    #p-------------------
    p = pygame.image.load('image/p.png')
    p_rect = p.get_rect(center = (150,50))
    screen.blit(p,p_rect)
    p_face = font_guide.render(": Pause", True, (255,255,255))
    p_face_rect = p_face.get_rect(center = (250, 50))
    screen.blit(p_face, p_face_rect)
    #u---------------------
    u = pygame.image.load('image/u.png')
    u_rect = u.get_rect(center = (700, 50))
    screen.blit(u, u_rect)
    u_face = font_guide.render(": Unpause", True, (255,255,255))
    u_face_rect = u_face.get_rect(center = (800,50))
    screen.blit(u_face, u_face_rect)
#------------------------------------------------BOSS-------------------------------------------------------------
def draw_boss(boss):
    for i in boss:
        screen.blit(maybay, i)
def creat_boss():
    new_boss = maybay.get_rect(center = (1000, random.randint(10,530)))
    return new_boss
def move_boss(boss):
    for i in boss:
        i.centerx -= vtboss
    return boss 
def draw_lazeboss(laze):
    for i in laze:
        screen.blit(lazeboss2, i)
def creat_lazeboss():
    new_laze = lazeboss2.get_rect(center = (boss2_rect.centerx - 150, random.randint(140,420)))
    return new_laze
def move_lazeboss(laze):
    for i in laze:
        i.centerx -= 10
    return laze
#-----------------------------------------------VẬT CẢN---------------------------------------------------------
#check vachạm----------
def check_vacham(vatcan):
    for i in vatcan:
        if car_rect.colliderect(i):
            vatcan.remove(i)
            vacham.play()
        
    return True
def check_vachamlaze(vatcan):
    for i in vatcan:
        for j in laze_list:
            if j.colliderect(i):
                no_rect = no.get_rect(center = (j.centerx+5, j.centery + 5))
                screen.blit(no,no_rect)
                vatcan.remove(i)
                laze_list.remove(j)
                return True
    return False
def ban_boss2(laze):
    for i in laze:
        if boss2_rect.colliderect(i):
            time_no = 10
            if time_no > 0:
                no_rect = no.get_rect(center = (i.centerx + 100, i.centery))
                screen.blit(no, no_rect)
                time_no -= 1
            laze.remove(i)
            laze_f.play()
            return True
    return False

#in hình vật cản
def draw_vatcan1(vatcan):
    for i in vatcan:
        screen.blit(br1, i)
def draw_vatcan2(vatcan):
    for i in vatcan:
        screen.blit(br2, i)
def draw_vatcan3(vatcan3):
    for i in vatcan3:
        screen.blit(br3, i)
def draw_vatcan4(vatcan4):
    for i in vatcan4:
        screen.blit(br4, i)
def draw_vatcan5(vatcan5):
    for i in vatcan5:
        screen.blit(meteor, i)
#--------1--------
def creat_vatcan_1():
    new_vatcan = br1.get_rect(center = (random.randint(10,900),600))
    return new_vatcan
def move_vatcan_1(vatcan):
    for i in vatcan:
        i.centery -= vtvt
        i.centerx += vtvt
    return vatcan
#--------2-------
def creat_vatcan_2():
    new_vatcan_2 = br2.get_rect(center = (random.randint(10,900), 600))
    return new_vatcan_2
def move_vatcan_2(vatcan2):
    for i in vatcan2:
        i.centery -= vtvt
        i.centerx -= vtvt
    return vatcan2
#------3---------
def creat_vatcan_3():
    new_vatcan_3 = br3.get_rect(center = (random.randint(10,900), -10))
    return new_vatcan_3
def move_vatcan_3(vatcan3):
    for i in vatcan3:
        i.centery += vtvt
        i.centerx += vtvt
    return vatcan3
#-------4------
def creat_vatcan_4():
    new_vatcan_4 = br4.get_rect(center = (random.randint(10,900), -10))
    return new_vatcan_4
def move_vatcan_4(vatcan4):
    for i in vatcan4:
        i.centery += vtvt
        i.centerx -= vtvt
    return vatcan4
#--------5------
def creat_vatcan_5():
    new_vatcan_5 = meteor.get_rect(center = (1000, random.randint(10,530)))
    return new_vatcan_5
def move_vatcan_5(vatcan5):
    for i in vatcan5:
        i.centerx -=vtvt
    return vatcan5
#---------------------------------------------------VẬT PHẨM-------------------------------------------------------
#check va chạm------
def tinhDiem(vatpham):
    for i in vatpham:
        if car_rect.colliderect(i):
            vatpham.remove(i)
            return True
    return False
#in hình vật phẩm
def draw_vatpham(vatpham):
    for i in vatpham:
        screen.blit(point, i)
def creat_vatpham():
    new_vatpham = point.get_rect(center = (960,random.randint(10,530)))
    return new_vatpham
def move_vatphanm(vatpham):
    for i in vatpham:
        i.centerx -= 1
    return vatpham
def draw_heart(mang):
    for i in mang:
        screen.blit(heart, i)
def creat_heart():
    new_heart = heart.get_rect(center = (960, random.randint(10,530)))
    return new_heart
def move_heart(mang):
    for i in mang:
        i.centerx -= 1
    return mang
def draw_battu(battu):
    for i in battu:
        screen.blit(bat_tu, i)
def creat_battu():
    new_battu = bat_tu.get_rect(center = (960, random.randint(10,530)))
    return new_battu
def draw_trangbi(vatpham):
    for i in vatpham:
        screen.blit(power, i)
def move_trangbi(vatpham):
    for i in vatpham:
        i.centerx -= 1
    return vatpham
def creat_trangbi():
    new_trangbi = power.get_rect(center = (960, random.randint(10, 530)))
    return new_trangbi
def draw_laze(lazes):
    for i in lazes:
        screen.blit(laze, i)
def move_laze(lazes):
    for i in lazes:
        if i.centerx < 1000:
            i.centerx += 4
        else:
            i.centery = -1000
    return lazes
def creat_laze():
    new_laze = laze.get_rect(center = (x+35,y))
    return new_laze
#---------------------------------------------------TÍNH ĐIỂM------------------------------------------------------
def score_display(game_state):
    if game_state == 'main game':
        score_face = fontPoint.render(str(score), True, (255,255,255))
        score_rect = score_face.get_rect(center = (920,50))
        screen.blit(score_face, score_rect)
        duong_di_face = fontPoint.render(str(man), True, (255,255,255))
        duong_di_rect = duong_di_face.get_rect(center = (920,100))
        screen.blit(duong_di_face,duong_di_rect)
        man_face = fontPoint.render(": " + str(so_mang), True, (255,255,255))
        man_rect = man_face.get_rect(center = (920,150))
        screen.blit(man_face, man_rect)
        screen.blit(heart,tym_rect)
        if man % 10 > 7 :
            if mau_boss2 >= 0:
                mau_boss2_face = fontPoint.render(str(mau_boss2), True, (255,255,255))
                mau_boss2_rect = mau_boss2_face.get_rect(center = (200, 500))
                screen.blit(mau_boss2_face, mau_boss2_rect)
    if game_state == 'game_over':
    #---------điểm vừa đạt được-----------    
        score_face = fontPoint.render("Point: " + str(score), True, (255,255,255))
        score_rect = score_face.get_rect(center = (100,300))
        screen.blit(score_face, score_rect)
    #----------điểm cao nhất--------------
        high_score_face = font_maxPoint.render("MaxPoint:"+str(max_score), True, (255,255,255))
        high_score_rect = high_score_face.get_rect(center = (160, 480))
        screen.blit(high_score_face, high_score_rect)
    #-------------level đạt được------------------
        score_face = fontPoint.render("LEVEL: " + str(man), True, (255,255,255))
        score_rect = score_face.get_rect(center = (800,300))
        screen.blit(score_face, score_rect)
    #----------level cao nhất--------------
        high_score_face = font_maxPoint.render("MaxLEVEL:"+str(man_max), True, (255,255,255))
        high_score_rect = high_score_face.get_rect(center = (750, 480))
        screen.blit(high_score_face, high_score_rect)
def updatePoint(score, max_score):
    if score > max_score:
        max_score = score
    return max_score
def updateLevel(man, man_max):
    if man > man_max:
        man_max = man
    return man_max     
#----------------------------------------------------START---------------------------------------------------------
screen = pygame.display.set_mode((960,540))
pygame.display.set_caption("FlappyBird in Space")
#-----------------logo
logo = pygame.image.load('image/br_icon (1).ico')
pygame.display.set_icon(logo)
#----------------------hinh nen cua game-----------
face = pygame.image.load('image/face.png')
face_rect = face.get_rect(center = (500,300))
hinhnen = pygame.image.load('image/hinhnen.png').convert()
hinhnen = pygame.transform.scale2x(hinhnen)
over = pygame.image.load('image/gameover.png')
over_rect = over.get_rect(center = (500, 120))
br = pygame.image.load('image/br1.png')
br = pygame.transform.scale2x(br)
br_rect = br.get_rect(center = (500, 270))
brstart_rect = br.get_rect(center = (500,400))
meteor = pygame.image.load('image/thienthach1.png')
meteor_rect = meteor.get_rect(center = (650, 220))
startting = pygame.image.load('image/start.png')
start_rect = startting.get_rect(center = (800, 100))
warning = pygame.image.load('image/warning.png')
warning_rect = warning.get_rect(center = (480,270))
#-----------------biến số-------------
hinhnen_x_pos = 0
x = 100
y = 540/2
vtbirt = 5
vtvt = 1
vtboss = 4
man = 0
man_max = 0
score = 0
max_score = 0
so_mang = 1
game_active = False
start = True
bird_moment = 0
timebattu = 0
timetrangbi = 0
hoisinh = 0
vacham_bird = 0
mau_boss2 = 500
time_no = 0
time_warning = 200
guide_game = True
cachchoix = True
pause_game = False
fontPoint = pygame.font.Font('font/04B_19.ttf', 50)
font_maxPoint = pygame.font.Font('font/04B_19.ttf', 60)
font_guide = pygame.font.Font('font/Cucho.otf', 30)
#---------------------xe in game
car = pygame.image.load('image/br1.png')
car_rect = car.get_rect(center = (100, 540/2))
def x_birdx(bird):
    new_bird = pygame.transform.rotozoom(bird, -bird_moment*3, 1)
    return new_bird
#--------------fpsgame
fps = pygame.time.Clock()
#----------------------------vật cản------------------
br1 = pygame.image.load('image/1tauvutruc1.png')
br2 = pygame.image.load('image/1tauvutruc2.png')
br3 = pygame.image.load('image/1tauvutruc3.png')
br4 = pygame.image.load('image/1tauvutruc4.png')
maybay = pygame.image.load('image/boss.png')
boss2 = pygame.image.load('image/boss2_4.png')
boss2_rect = boss2.get_rect(center = (1200,280))
lazeboss2 = pygame.image.load('image/lazeboss.png')
lazeboss2_list = []
no = pygame.image.load('image/no.png')
no_rect = no.get_rect(center = (0,0))
vatcan_list1 = []
vatcan_list2 = []
vatcan_list3 = []
vatcan_list4 = []
vatcan_list5 = []
vatcan_boss = []
trangbi_list = []
laze_list = []
#----------------------vật phẩm--------------
point = pygame.image.load('image/apple.png')
vatpham_list =[]
point_rect = point.get_rect(center = (860, 50))
heart = pygame.image.load('image/heart1.png')
heart_list = []
tym_rect = heart.get_rect(center = (860, 150))
bat_tu = pygame.image.load('image/shield1.png')
battu_list = []
shield = pygame.image.load('image/shield1.png')
power = pygame.image.load('image/power.png')
sung = pygame.image.load('image/sung.png')
laze = pygame.image.load('image/laze.png')
laze.get_rect(center = (x,y))
#-----------tạo timer------------
spawn1 = pygame.USEREVENT
time1 = 4000
pygame.time.set_timer(spawn1, time1)
spawnPoint = pygame.USEREVENT + 1
time2 = 9000
pygame.time.set_timer(spawnPoint, time2)
spawnHeart = pygame.USEREVENT + 2
time3 = 30000
pygame.time.set_timer(spawnHeart, time3)
spawnboss = pygame.USEREVENT + 3
time4 = 700
pygame.time.set_timer(spawnboss, time4)
spawn_battu = pygame.USEREVENT + 4
time5 = 40000
pygame.time.set_timer(spawn_battu, time5)
spawn_trangbi = pygame.USEREVENT + 5
time6 = 50000
pygame.time.set_timer(spawn_trangbi, time6)
spawn_lazeboss2 = pygame.USEREVENT + 6
time7 = 600
pygame.time.set_timer(spawn_lazeboss2, time7)
#-------âm thanh trong game----------------------------
vaogame = pygame.mixer.Sound('sound/sfx_swooshing.wav')
vacham = pygame.mixer.Sound('sound/sfx_hit.wav')
diem = pygame.mixer.Sound('sound/sfx_point.wav')
die = pygame.mixer.Sound('sound/sfx_die.wav')
laze_f = pygame.mixer.Sound('sound/laze.mp3')
shield_f = pygame.mixer.Sound('sound/siu.mp3')
thienthach_f = pygame.mixer.Sound('sound/banthienthach (2).mp3')
vatcan_f = pygame.mixer.Sound('sound/banmaybay.mp3')
warning_f = pygame.mixer.Sound('sound/warning.mp3')
intro = pygame.mixer.music
intro.load('sound/intro.wav')
# intro.set_volume(1)
intro.play(-1)
start_f = pygame.mixer.Sound('sound/sfx_start1.mp3')
while True:
    fps.tick(60)
    hinhnen_x_pos -= 1
    draw_hinhnen()
    if hinhnen_x_pos <= -960:
        hinhnen_x_pos = 0
        if game_active == True and start == False:
                man += 1
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1 and start == True:
                game_active = True
                intro.set_volume(0.03)
                start_f.play()
                start = False
                vatcan_list1.clear()
                vatcan_list2.clear()
                vatcan_list3.clear() 
                vatcan_list4.clear()
                vatcan_list5.clear()
                vatpham_list.clear()
                battu_list.clear()
                heart_list.clear()
                vatcan_boss.clear()
                trangbi_list.clear()
                laze_list.clear()
                car_rect.center = (x, y)
                score = 0
                vtvt = 1
                man = 0
                so_mang = 1
                vtboss = 4
                time1 = 3500
                time2 = 9000
                time3 = 30000
                time4 = 700
                time5 = 40000
                time6 = 50000
                timeman = 10000
                x = 100
                y = 540/2
                timetrangbi = 0
                hinhnen_x_pos = 0
                time_warning = 200
                mau_boss2 = 500
                pygame.time.set_timer(spawn_trangbi, time6)
                pygame.time.set_timer(spawn_battu, time5)
                pygame.time.set_timer(spawnboss, time4)
                pygame.time.set_timer(spawnHeart, time3)
                pygame.time.set_timer(spawn1, time1)
                pygame.time.set_timer(spawnPoint, time2)
            elif event.key == pygame.K_p:
                pause()
            elif event.key == pygame.K_1 and game_active == False and start == False and pause_game == False:
                start_f.play()
                game_active = True
                laze_list.clear()
                vatcan_list1.clear()
                vatcan_list2.clear()
                vatcan_list3.clear() 
                vatcan_list4.clear()
                vatcan_list5.clear()
                vatpham_list.clear()
                battu_list.clear()
                heart_list.clear()
                vatcan_boss.clear()
                trangbi_list.clear()
                laze_list.clear()
                car_rect.center = (x, y)
                score = 0
                vtvt = 1
                man = 0
                so_mang = 1
                vtboss = 4
                time1 = 3500
                time2 = 9000
                time3 = 30000
                time4 = 700
                time5 = 40000
                time6 = 50000
                x = 100
                y = 540/2
                timetrangbi = 0
                hinhnen_x_pos = 0
                time_warning = 200
                mau_boss2 = 500
                pygame.time.set_timer(spawn_trangbi, time6)
                pygame.time.set_timer(spawn_battu, time5)
                pygame.time.set_timer(spawnboss, time4)
                pygame.time.set_timer(spawnHeart, time3)
                pygame.time.set_timer(spawn1, time1)
                pygame.time.set_timer(spawnPoint, time2)
        if game_active == True and pause_game == False:
            if man % 10 <= 4 or man % 10 > 7:
                if event.type == spawn1:
                    vatcan_list1.append(creat_vatcan_1())
                    vatcan_list2.append(creat_vatcan_2())   
                    vatcan_list3.append(creat_vatcan_3())
                    vatcan_list4.append(creat_vatcan_4())
                    vatcan_list5.append(creat_vatcan_5())
            if man % 10 > 4 and man % 10 <= 7:
                if event.type == spawnboss:
                    vatcan_boss.append(creat_boss())
            if man % 10 > 7 and mau_boss2 > 0:
                if event.type == spawn_lazeboss2 and game_active == True:
                    laze_f.play()
                    lazeboss2_list.append(creat_lazeboss())
            if event.type == spawnPoint:
                vatpham_list.append(creat_vatpham())
            if event.type == spawnHeart:
                heart_list.append(creat_heart())
            if event.type == spawn_battu:
                battu_list.append(creat_battu())
            if event.type == spawn_trangbi and man % 10 < 7:
                trangbi_list.append(creat_trangbi())
    phim = pygame.key.get_pressed()
    if man % 10 <= 4:
        if (man + 1) % 2 == 0:
            vtvt += 0.0004
            time1 /= 3
    if man % 10 > 4 and man % 10 <= 7:
        if (man + 1) % 2 == 0:
            vtboss += 0.0004
            time4 /= 3
    if man % 10 == 7 and time_warning > 0:
        if hinhnen_x_pos <= -700:
            if time_warning % 10 == 0:
                screen.blit(warning, warning_rect)
            else:
                pass
            time_warning -= 1
            warning_f.play() 
    if man % 10 > 7  and game_active == True and mau_boss2 > -5:
        if boss2_rect.centerx >= 900:
            boss2_rect.centerx -= 1
        screen.blit(boss2, boss2_rect)
        if ban_boss2(laze_list):
            mau_boss2 -= 5
        if car_rect.colliderect(boss2_rect):
            vacham.play()
            so_mang = 0
    if mau_boss2 <= 0 or (man >= 10 and man % 10 == 0):
        if mau_boss2 == 0:
            score += 20
            mau_boss2 = -5
        if boss2_rect.centerx <= 1200:
            boss2_rect.centerx += 1
        screen.blit(boss2, boss2_rect)
    if start == True and guide_game == True and cachchoix == True:
        game_start()
    if phim[pygame.K_2]:
        game_guide()
        guide_game = False
    else:
        guide_game = True
    if phim[pygame.K_3]:
        cachchoix = False
        cachchoi()
    else:
        cachchoix = True
    if game_active == True and start == False:
        if hinhnen_x_pos <= -960:
            man += 1
        #di chuyển của chim
        x_bird = x_birdx(car)
        if phim[pygame.K_LEFT] and x >= vtbirt+5:
            x -= vtbirt
        if phim[pygame.K_RIGHT] and x <= 950:
            x += vtbirt
        if phim[pygame.K_SPACE]:
            if y >= 10:
                bird_moment = -4
        bird_moment += 1
        if bird_moment > vtbirt:
            bird_moment = vtbirt  
        y += bird_moment
        if y >= 560:
            die.play()
            so_mang = 0
        #----------------------------------vật cản--------------------------------------------
        #--------di chuyển của vật cản 1-----
        vatcan_list1 = move_vatcan_1(vatcan_list1)
        draw_vatcan1(vatcan_list1)
        #----2
        vatcan_list2 = move_vatcan_2(vatcan_list2)
        draw_vatcan2(vatcan_list2)
        #----3
        vatcan_list3 = move_vatcan_3(vatcan_list3)
        draw_vatcan3(vatcan_list3)
        #----4
        vatcan_list4 = move_vatcan_4(vatcan_list4)
        draw_vatcan4(vatcan_list4)
        #----5
        vatcan_list5 = move_vatcan_5(vatcan_list5)
        draw_vatcan5(vatcan_list5)
        vatcan_boss = move_boss(vatcan_boss)
        draw_boss(vatcan_boss)
        #--------------------------------vật phẩm--------------------------------------------
        vatpham_list = move_vatphanm(vatpham_list)
        draw_vatpham(vatpham_list)
        if tinhDiem(vatpham_list) == True:
            diem.play()
            score += 1
        heart_list = move_heart(heart_list)
        draw_heart(heart_list)
        if tinhDiem(heart_list) == True and so_mang < 3:
            diem.play()
            so_mang += 1
        #---------------------Trang bị---------------------------------------------------
        trangbi_list = move_trangbi(trangbi_list)
        draw_trangbi(trangbi_list)
        if tinhDiem(trangbi_list):
            timetrangbi = 600
        if timetrangbi > 0:
            sung_rect = sung.get_rect(center = (x,y+9))
            if timetrangbi % 30 == 0:
                laze_f.play()
                laze_list.append(creat_laze())
            if timetrangbi >= 100:
                screen.blit(sung,sung_rect)
            else:
                if timetrangbi % 5 == 0:
                    screen.blit(sung,sung_rect)
                else:
                    pass
            timetrangbi -= 1
        if man % 10 > 7 and mau_boss2 >= 0:
            sung_rect = sung.get_rect(center = (x,y+9))
            if hinhnen_x_pos % 15 == 0:
                laze_f.play()
                laze_list.append(creat_laze())
            if man % 10 == 9:
                if hinhnen_x_pos <= -700:
                    if hinhnen_x_pos % 10 == 0:
                        screen.blit(sung,sung_rect)
                else:
                    pass
            elif man % 10 >= 8 and man % 10 <= 9:
                screen.blit(sung,sung_rect)
        if check_vachamlaze(vatcan_boss) == True or check_vachamlaze(vatcan_list1) == True or check_vachamlaze(vatcan_list2) == True or check_vachamlaze(vatcan_list3) == True or check_vachamlaze(vatcan_list4) == True:
            vatcan_f.play()
        if check_vachamlaze(vatcan_list5) == True:
            thienthach_f.play()
        laze_list = move_laze(laze_list)
        draw_laze(laze_list)
        #--------va chạm-------------
        if so_mang == 0:
            game_active = False
        #---------------------------------điểm------------------------------
        score_display('main game')
        #------------------bất tử----------------------------
        battu_list = move_vatphanm(battu_list)
        draw_battu(battu_list)
        if tinhDiem(battu_list) == True:
            shield_f.play()
            timebattu = 500
        if timebattu > 0:
            shiled_rect = shield.get_rect(center = (x+3, y+10))
            if timebattu > 120:
                screen.blit(shield, shiled_rect)
                screen.blit(x_bird, car_rect)
            if check_vacham(lazeboss2_list) == False or check_vacham(vatcan_boss) == False or check_vacham(vatcan_list1) == False or check_vacham(vatcan_list2) == False or check_vacham(vatcan_list3) == False or check_vacham(vatcan_list4) == False or check_vacham(vatcan_list5) == False:
                so_mang = so_mang
            timebattu -= 1
            if timebattu < 120 and timebattu > 60:
                if timebattu % 10 == 0:
                    screen.blit(shield, shiled_rect)
                    screen.blit(x_bird, car_rect)
                else:
                    pass
                    screen.blit(x_bird, car_rect)
            if timebattu < 60:
                if timebattu % 2 == 0:
                    screen.blit(shield, shiled_rect)
                    screen.blit(x_bird, car_rect)
                else:
                    pass
                    screen.blit(x_bird, car_rect)
        if timebattu <= 0:
            if hoisinh >= 0:
                if check_vacham(lazeboss2_list) == False or check_vacham(vatcan_boss) == False or check_vacham(vatcan_list1) == False or check_vacham(vatcan_list2) == False or check_vacham(vatcan_list3) == False or check_vacham(vatcan_list4) == False or check_vacham(vatcan_list5) == False:
                    hoisinh = -100
                    so_mang -= 1
            if hoisinh >= -100 and hoisinh < 0:
                if check_vacham(lazeboss2_list) == False or check_vacham(vatcan_boss) == False or check_vacham(vatcan_list1) == False or check_vacham(vatcan_list2) == False or check_vacham(vatcan_list3) == False or check_vacham(vatcan_list4) == False or check_vacham(vatcan_list5) == False:
                    so_mang = so_mang
            if hoisinh >= 0:
                screen.blit(x_bird,car_rect)
            if hoisinh >= -100 and hoisinh <= 0:
                if hoisinh % 2 == 0:
                    screen.blit(x_bird,car_rect)
                else:
                    pass
                hoisinh+=1
        car_rect.center = (x,y)
        #--------------------lazeboss2-----------------------
        lazeboss2_list = move_lazeboss(lazeboss2_list)
        draw_lazeboss(lazeboss2_list)
    if start == False and game_active == False and pause_game == False:
        max_score = updatePoint(score, max_score)
        man_max = updateLevel(man, man_max)
        score_display('game_over')
        game_over()
        #----------------ghi dữ liệu điểm max vào file----------------
        point_file_max = 0
        with open('data/dulieudiemmax.txt', 'r') as rf:
            point_file = rf.readline()
            point_file_max = int(point_file)
        if point_file_max > max_score:
            max_score = point_file_max
        else:
            open('data/dulieudiemmax.txt', 'w').write(str(max_score))
        #----------------ghi dữ liệu màn max vào file-----------------
        man_file_max = 0
        with open('data/dulieumanmax.txt', 'r') as rf:
            man_file = rf.readline()
            man_file_max = int(man_file)
        if man_file_max > man_max:
            man_max = man_file_max
        else:
            open('data/dulieumanmax.txt', 'w').write(str(man_max))


    pygame.display.update()
