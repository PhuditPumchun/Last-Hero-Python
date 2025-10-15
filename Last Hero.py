import pygame
import pygame.freetype
import random
import button
import threading
from pygame import mixer


pygame.init()

clock = pygame.time.Clock()
fps = 60

# game window
bottom_panel = 150
screen_width = 1280
screen_height = 570 + bottom_panel

# set display
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Last Hero')

# define game variables
current_fighter = 1
total_fighters = 2
action_cooldown = 0
action_wait_time = 90
attack = False
potion = False
potion_effect = 120
clicked = False
game_over = 0

font = pygame.freetype.Font('rpg-font.ttf', 26)

# declare color
red = (255, 0, 0)
white = (255, 255, 255)
green = (0, 255, 0)

# MENU Session
bgImg = pygame.image.load('mainMenu/mainbg.jpg')  # Load mainBG
bgImg = pygame.transform.scale(bgImg, (1280, 720))

heroImg = pygame.image.load('mainMenu/hero2D.png')  # Load heroIMG
heroImg = pygame.transform.scale(heroImg, (800, 800))

gameLogo = pygame.image.load('mainMenu/gameLogo.png')  # Load Logo
gameLogo = pygame.transform.scale(gameLogo, (450, 225))

startImg = pygame.image.load('mainMenu/startButton.png').convert_alpha()  # Load starbuttonpic
creditImg = pygame.image.load('mainMenu/creditButton.png').convert_alpha()  # Load Creditburronpic
quitImg = pygame.image.load('mainMenu/quitButton.png').convert_alpha()  # Load quitbuttonpic
backImg = pygame.image.load('mainMenu/back.png').convert_alpha()  # Load


credit1Img = pygame.image.load('credit/credit1.png').convert_alpha()
credit2Img = pygame.image.load('credit/credit2.png').convert_alpha()
credit3Img = pygame.image.load('credit/credit3.png').convert_alpha()

startButton = button.Button(screen, 922,425, startImg,0.25,0.25)  # use button function
creditButton = button.Button(screen,1022, 425, creditImg , 0.25, 0.25)  # use button function
quitButton = button.Button(screen, 1122, 425, quitImg ,0.25 , 0.25) # use button function
backButton = button.Button(screen, 1120, 603, backImg ,0.143 , 0.143) # use button function

def bg(x, y):  # display bg
    screen.blit(bgImg, (x, y))

def hero(x, y):  # display hero
    screen.blit(heroImg, (x, y))


def logo(x, y):  # display logo
    screen.blit(gameLogo, (x, y))

def mainBGM(): #main menu bgm
    pygame.mixer.music.load('sound/mainmenuBGM.wav')
    pygame.mixer.music.play(-1)

def credit1(x,y): #credit1
    screen.blit(credit1Img,(x,y))

def credit2(x,y): #credit2
    screen.blit(credit2Img,(x,y))

def credit3(x,y): #credit3
    screen.blit(credit3Img,(x,y))

#LOADING SESSION

FONT = pygame.font.SysFont("Ancient Modern Tales", 100)
loadingBG = pygame.image.load('loadingscreen/Loading_BG.jpg')

loading_bar = pygame.image.load("loadingScreen/Loading_Bar.png")
loading_bar_rect = loading_bar.get_rect(midbottom=(640, 720))
loading_finished = False
loading_progress = 0
loading_bar_width = 10

fade_out_alpha = 0
fade_out_surface = pygame.Surface((1280, 720))
fade_out_surface.set_alpha(fade_out_alpha)


def doWork():
    global loading_finished, loading_progress

    WORK = 200000000

    for i in range(WORK):

        # Update loading progress based on the actual work being done
        loading_progress = i / WORK  # Update progress between 0 and 1

    loading_finished = True

threading.Thread(target=doWork).start()


#Fight Session
# load images
# background image
background1 = pygame.image.load('background/bg1.jpg').convert_alpha()
background2 = pygame.image.load('background/bg2.jpg').convert_alpha()
background3 = pygame.image.load('background/bg3.jpg').convert_alpha()
background4 = pygame.image.load('background/bg4.jpg').convert_alpha()
background5 = pygame.image.load('background/bg5.jpg').convert_alpha()

# panel image
panel_img = pygame.image.load('background/panel.png').convert_alpha()
#button images
potion_img = pygame.image.load('Item/Health Potion.png').convert_alpha()
sword_img = pygame.image.load('Item/Ancient Sword.png').convert_alpha()
defeat_img = pygame.image.load('icon/defeat.png').convert_alpha()
victory_img = pygame.image.load('icon/victory.png').convert_alpha()
next_img = pygame.image.load('icon/next.png').convert_alpha()
restart_img = pygame.image.load('icon/restart.png').convert_alpha()

def draw_text(text, font, text_col, x, y):
    img, _ = font.render(text, text_col)
    screen.blit(img, (x, y))

# function for drawing background
def draw_bg1():
    screen.blit(background1, (0, -150))
def draw_bg2():
    screen.blit(background2, (0, -150))
def draw_bg3():
    screen.blit(background3, (0, -150))
def draw_bg4():
    screen.blit(background4, (0, -150))
def draw_bg5():
    screen.blit(background5, (0, -150))

def draw_panel(monster):
    # draw panel rectangle
    screen.blit(panel_img, (0, screen_height - bottom_panel))
    # show mc stats
    draw_text(f'{mc.name} {mc.hp}', font, white, 122, screen_height - bottom_panel + 40)

    # show name and health
    draw_text(f'{monster.name} {monster.hp}', font, white, 870, screen_height - bottom_panel + 40)


class NPC:
    def __init__(self, name, max_hp, critrate, critDMGStats, strength, potions, x, y, size, idle_frame, attack_frame, hurt_frame, death_frame,item_frame, is_flip):
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp
        self.critrate = critrate
        self.critDMGStats = critDMGStats
        self.strength = strength
        self.start_potions = potions
        self.potions = potions
        self.alive = True
        self.animation_list = []
        self.frame_index = 0
        self.action = 0  # 0:idle, 1:attack, 2:hurt, 3:dead
        self.update_time = pygame.time.get_ticks()
        # load idle images
        temp_list = []
        for i in range(idle_frame):
            img = pygame.image.load(f'sprite/{self.name}/idle/{i}.png')
            img = pygame.transform.scale(img, (img.get_width() * size, img.get_height() * size))
            if is_flip:
                img = pygame.transform.flip(img, True, False)
            temp_list.append(img)
        self.animation_list.append(temp_list)
        # load attack images
        temp_list = []
        for i in range(attack_frame):
            img = pygame.image.load(f'sprite/{self.name}/Attack/{i}.png')
            img = pygame.transform.scale(img, (img.get_width() * size, img.get_height() * size))
            if is_flip:
                img = pygame.transform.flip(img, True, False)
            temp_list.append(img)
        self.animation_list.append(temp_list)
        # load hurts images
        temp_list = []
        for i in range(hurt_frame):
            img = pygame.image.load(f'sprite/{self.name}/Hurt/{i}.png')
            img = pygame.transform.scale(img, (img.get_width() * size, img.get_height() * size))
            if is_flip:
                img = pygame.transform.flip(img, True, False)
            temp_list.append(img)
        self.animation_list.append(temp_list)
        # load death images
        temp_list = []
        for i in range(death_frame):
            img = pygame.image.load(f'sprite/{self.name}/Death/{i}.png')
            img = pygame.transform.scale(img, (img.get_width() * size, img.get_height() * size))
            if is_flip:
                img = pygame.transform.flip(img, True, False)
            temp_list.append(img)
        self.animation_list.append(temp_list)

        temp_list = []
        for i in range(item_frame):
            img = pygame.image.load(f'sprite/{self.name}/Item/{i}.png')
            img = pygame.transform.scale(img, (img.get_width() * size, img.get_height() * size))
            if is_flip:
                img = pygame.transform.flip(img, True, False)
            temp_list.append(img)
        self.animation_list.append(temp_list)


        self.animation_list.append(temp_list)
        self.image = self.animation_list[self.action][self.frame_index]
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

    def update(self):
        animation_cooldown = 100
        # handle animation
        if self.action < len(self.animation_list):  # Check if action is within the valid range
            # update image
            if self.frame_index < len(
                    self.animation_list[self.action]):  # Check if frame_index is within the valid range
                self.image = self.animation_list[self.action][self.frame_index]
            # check if enough time has passed since the last update
            if pygame.time.get_ticks() - self.update_time > animation_cooldown:
                self.update_time = pygame.time.get_ticks()
                self.frame_index += 1
            # if the animation has run out then reset back to the start
            if self.frame_index >= len(self.animation_list[self.action]):
                if self.action == 3:
                    self.frame_index = len(self.animation_list[self.action]) - 1
                else :
                    self.idle()

    def draw(self):
        screen.blit(self.image, self.rect)

    def idle(self):
        # set variables to idle animation
        self.action = 0
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()

    def attack(self, target):
        # Deal damage to the enemy
        critrand = random.randint(1, 100)  # Generate a random number between 1 and 100
        if critrand <= self.critrate:
            # Critical hit occurs
            critDMG = self.strength * (self.critDMGStats / 100)  # Calculate critical damage
            damage = self.strength + critDMG
        else:
            damage = self.strength

        target.hp -= damage

        # run enemy hurts animation
        target.hurt()

        # Check if the target has died
        if target.hp < 1:
            target.hp = 0
            target.alive = False
            target.death()


        # Set variables to attack animation
        self.action = 1
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()


    def hurt(self):
        # set variables to hurt animation
        self.action = 2
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()

    def death(self):
        # set variables to death animation
        self.action = 3
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()

    def reset(self):
        self.alive = True
        self.potions = self.start_potions
        self.hp = self.max_hp
        self.frame_index = 0
        self.action = 0
        self.update_time = pygame.time.get_ticks()

    def item(self):
            # set variables to death animation
            self.action = 4
            self.frame_index = 0
            self.update_time = pygame.time.get_ticks()


class HealthBar:
    def __init__(self, x, y, hp, max_hp):
        self.x = x
        self.y = y
        self.hp = hp
        self.max_hp = max_hp

    def draw(self, hp):
        # update with new health
        self.hp = hp
        # calculate health ratio
        ratio = self.hp / self.max_hp
        pygame.draw.rect(screen, red, (self.x, self.y, 150, 20))
        pygame.draw.rect(screen, green, (self.x, self.y, 150 * ratio, 20))

#    def __init__(self, name, max_hp, critrate, critDMGStats, strength, potions, x, y, size, idle_frame, attack_frame, hurt_frame, death_frame,item_frame, is_flip):

mc = NPC("Hero", 200,50,80,70, 1, 420, 420, 7, 4, 5,3,7,3, False)
chicken = NPC("Chicken", 50,0,0 ,1, 0, 860, 480, 5, 4, 4,4,2,0,False)
golem = NPC("Guardian golem", 250,5,20,25,0,860,350,5,4,9,8,24,0, True)
bringer = NPC("Bringer of death", 150,10,25,50, 0, 630, 225, 7, 8, 10,3,10,0, False)
king = NPC("Corrupted King", 200,20,25,75, 0, 900, 245, 6, 8, 12,4,6,0, True)
lasthero = NPC("Last Hero", 300,25,20,70, 0, 860, 335, 9, 8, 12,5,23,0, True)
troll = NPC("troll", 999,999,999 ,999, 999, 860, 480, 1, 45, 0,0,0,0,False)


mc_health_bar = HealthBar(100, screen_height - bottom_panel + 80, mc.hp, mc.max_hp)
chicken_health_bar = HealthBar(870, screen_height - bottom_panel + 80, chicken.hp, chicken.max_hp)
golem_health_bar = HealthBar(870, screen_height - bottom_panel + 80, golem.hp, golem.max_hp)
bringer_health_bar = HealthBar(870,screen_height - bottom_panel + 80, bringer.hp, bringer.max_hp)
king_health_bar = HealthBar(870,screen_height - bottom_panel + 80, king.hp, king.max_hp)
lasthero_health_bar = HealthBar(870,screen_height - bottom_panel + 80, lasthero.hp, lasthero.max_hp)


#create buttons
potion_button = button.Button(screen, 300, screen_height - bottom_panel + 55, potion_img, 4, 4)
attack_button = button.Button(screen, 400, screen_height - bottom_panel + 55, sword_img, 4, 4)
next_button = button.Button(screen,575,430,next_img,0.08,0.08)
restart_button = button.Button(screen, 575, 490, restart_img, 0.08, 0.08)
nextCD_button = button.Button(screen,1000,600,next_img,0.08,0.08)

run = True
state = "menu"


def chickensound():
     pygame.mixer.music.load('sound/chickenfight.mp3')
     pygame.mixer.music.play(-1)

def golemsound():
    pygame.mixer.music.load('sound/golemfight.mp3')
    pygame.mixer_music.play(-1)

def bringersound():
    pygame.mixer.music.load('sound/bringerfight.mp3')
    pygame.mixer_music.play(-1)

def kingsound():
    pygame.mixer.music.load('sound/kingfight.mp3')
    pygame.mixer_music.play(-1)

def lastherosound():
    pygame.mixer.music.load('sound/lastherofight.mp3')
    pygame.mixer.music.play(-1)

def creditsound():
    pygame.mixer.music.load('sound/Credit.mp3')
    pygame.mixer.music.play(-1)

attack_sound = pygame.mixer.Sound("sound/attack.mp3")
item_sound = pygame.mixer.Sound("sound/item.mp3")


mainBGM()
while run:
    clock.tick(fps)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            clicked = True
        else:
            clicked = False


    if state == "menu":

        screen.fill(white)
        bg(0, 0)
        hero(-200, 0)
        logo(833, 266)
        if startButton.draw():
            state = "loading"
            pygame.mixer.music.fadeout(1000)
        if creditButton.draw():
            state = "credit1"
            pygame.mixer.music.fadeout(1000)
            creditsound()
        if quitButton.draw():
            run = False

    if state == "loading":
        chickensound()
        pygame.mixer.music.set_volume(0.5)
        screen.fill((0, 0, 0))
        screen.blit(loadingBG, (0, 0))

        if not loading_finished:
            # Update loading bar
            loading_bar_width = loading_progress * 1280  # Update based on progress
            loading_bar = pygame.transform.scale(loading_bar, (int(loading_bar_width), 40))
            loading_bar_rect = loading_bar.get_rect(midbottom=(640, 720))

            # Draw loading bar without the background
            screen.blit(loading_bar, loading_bar_rect)

            # Start the loading thread if it hasn't been started yet
            if not threading.active_count():
                threading.Thread(target=doWork).start()

        # Check if loading is finished
        if loading_finished:
            state = "s1"

    if state == "credit1":
        credit1(0,0)
        if backButton.draw():
            state = 'menu'
            pygame.mixer.music.fadeout(1000)
            mainBGM()
        if nextCD_button.draw():
            state = "credit2"

    if state == "credit2":
        credit2(0, 0)
        if backButton.draw():
            state = "credit1"
        if nextCD_button.draw():
            state = "credit3"

    if state == "credit3":
        credit3(0,0)
        if backButton.draw():
            state = "credit2"

    if state == "s1":

        # draw background
        draw_bg1()
        # draw panel
        draw_panel(chicken)
        mc_health_bar.draw(mc.hp)
        chicken_health_bar.draw(chicken.hp)

        # draw fighter
        mc.draw()
        mc.update()
        chicken.draw()
        chicken.update()
        attack = False
        potion = False
        target = None
        # make sure mouse is visible
        pygame.mouse.set_visible(True)
        pos = pygame.mouse.get_pos()

        # hide mouse
        if attack_button.draw():
            pygame.mouse.set_visible(False)
            # show sword in place of mouse cursor
            # and chicken.alive == True

            if clicked == True:
                attack = True
                target = chicken

        if potion_button.draw():
            potion = True
                # show number of potions remaining
        draw_text(str(mc.potions), font, white, 325, screen_height - bottom_panel + 30)
        if attack_button.draw():
            attack = True

        # player action
        if game_over == 0:
            if mc.alive == True:
                if current_fighter == 1:
                    action_cooldown += 1
                    if action_cooldown >= action_wait_time:
                        # look for player action
                        # attack
                            if attack == True and target != None:
                                pygame.mixer.Sound.play(attack_sound)
                                mc.attack(target)
                                current_fighter += 1
                                action_cooldown = 0
                                # potion
                            if potion == True:
                                pygame.mixer.Sound.play(item_sound)
                                if mc.potions > 0:
                                        #check if the potion would heal the player beyond max health
                                    if mc.max_hp - mc.hp > potion_effect:
                                        heal_amount = potion_effect
                                    else:
                                        heal_amount = mc.max_hp - mc.hp
                                    mc.hp += heal_amount
                                    mc.potions -= 1
                                    mc.item()
                                    current_fighter += 1
                                    action_cooldown = 0
        else:
            game_over = -1

        # enemy action
        if current_fighter == 2:
            if chicken.alive == True:
                action_cooldown += 1
                if action_cooldown >= action_wait_time:
                    if (chicken.hp / chicken.max_hp) < 0.5 and chicken.potions > 0:
                        # check if the potion would heal the chicken beyond max health
                        if chicken.max_hp - chicken.hp > potion_effect:
                            heal_amount = potion_effect
                        else:
                            heal_amount = chicken.max_hp - chicken.hp
                        chicken.hp += heal_amount
                        chicken.potions -= 0
                    # attack
                    else:
                        chicken.attack(mc)
                        current_fighter += 1
                        action_cooldown = 0
            else:
                current_fighter += 1

        # if all fighters have had a turn then reset
        if current_fighter > total_fighters:
            current_fighter = 1

        alive_chicken = 0
        if chicken.alive == True:
            alive_chicken += 1
        if chicken.hp <= 0:
            game_over = 1
        if mc.hp <= 0:
            game_over = -1

        # check if game is over
        if game_over != 0:
            pygame.mixer.music.fadeout(1000)
            if game_over == 1:
                screen.blit(victory_img,(525, 250))
            if game_over == -1:
                screen.fill(white)
                troll.draw()
                troll.update()
                screen.blit(defeat_img, (290, 50))

            if next_button.draw():
                golemsound()
                if mc.hp < 200:
                    if mc.hp <= 180:
                        mc.hp +=30
                    elif mc.hp >= 180:
                        mc.hp = mc.max_hp
                state = "s2"
                game_over = 0

            if restart_button.draw():
                state = "menu"
                mainBGM()
                mc.reset()
                chicken.reset()
                current_fighter = 1
                game_over = 0

    if state == "s2":
            # draw background
            draw_bg2()
            # draw panel
            draw_panel(golem)
            mc_health_bar.draw(mc.hp)
            golem_health_bar.draw(golem.hp)

            # draw fighter
            mc.draw()
            mc.update()
            golem.draw()
            golem.update()
            attack = False
            potion = False
            target = None
            # make sure mouse is visible
            pygame.mouse.set_visible(True)
            pos = pygame.mouse.get_pos()

            # hide mouse
            if attack_button.draw():
                pygame.mouse.set_visible(False)
                # show sword in place of mouse cursor
                # and chicken.alive == True

                if clicked == True:
                    attack = True
                    target = golem

            if potion_button.draw():
                potion = True
                    # show number of potions remaining
            draw_text(str(mc.potions), font, white, 325, screen_height - bottom_panel + 30)
            if attack_button.draw():
                attack = True

            # player action
            if game_over == 0:
                if mc.alive == True:
                    if current_fighter == 1:
                        action_cooldown += 1
                        if action_cooldown >= action_wait_time:
                            # look for player action
                            # attack
                                if attack == True and target != None:
                                    pygame.mixer.Sound.play(attack_sound)
                                    mc.attack(target)
                                    current_fighter += 1
                                    action_cooldown = 0
                                    # potion
                                if potion == True:
                                    pygame.mixer.Sound.play(item_sound)
                                    if mc.potions > 0:
                                            #check if the potion would heal the player beyond max health
                                        if mc.max_hp - mc.hp > potion_effect:
                                            heal_amount = potion_effect
                                        else:
                                            heal_amount = mc.max_hp - mc.hp
                                        mc.hp += heal_amount
                                        mc.potions -= 1
                                        mc.item()
                                        current_fighter += 1
                                        action_cooldown = 0
            else:
                game_over = -1

            # enemy action
            if current_fighter == 2:
                if golem.alive == True:
                    action_cooldown += 1
                    if action_cooldown >= action_wait_time:
                        if (golem.hp / golem.max_hp) < 0.5 and golem.potions > 0:
                            # check if the potion would heal the chicken beyond max health
                            if golem.max_hp - golem.hp > potion_effect:
                                heal_amount = potion_effect
                            else:
                                heal_amount = golem.max_hp - golem.hp
                            golem.hp += heal_amount
                            golem.potions -= 0
                        # attack
                        else:
                            golem.attack(mc)
                            current_fighter += 1
                            action_cooldown = 0
                else:
                    current_fighter += 1

            # if all fighters have had a turn then reset
            if current_fighter > total_fighters:
                current_fighter = 1

            alive_golem = 0
            if golem.alive == True:
                alive_golem += 1
            if golem.hp <= 0:
                game_over = 1
            if mc.hp <= 0:
                game_over = -1

            # check if game is over
            if game_over != 0:
                pygame.mixer.music.fadeout(1000)
                if game_over == 1:
                    screen.blit(victory_img,(525, 250))
                if game_over == -1:
                    screen.fill(white)
                    troll.draw()
                    troll.update()
                    screen.blit(defeat_img, (290, 50))

                if next_button.draw():
                    bringersound()
                    if mc.hp < 200:
                        if mc.hp <= 180:
                            mc.hp += 30
                        elif mc.hp >= 180:
                            mc.hp = mc.max_hp
                    state = "s3"
                    game_over = 0

                if restart_button.draw():
                    state = "menu"
                    mainBGM()
                    mc.reset()
                    chicken.reset()
                    golem.reset()
                    current_fighter = 1
                    game_over = 0

    if state == "s3":
        # draw background
        draw_bg3()
        # draw panel
        draw_panel(bringer)
        mc_health_bar.draw(mc.hp)
        bringer_health_bar.draw(bringer.hp)

        # draw fighter
        mc.draw()
        mc.update()
        bringer.draw()
        bringer.update()
        attack = False
        potion = False
        target = None
        # make sure mouse is visible
        pygame.mouse.set_visible(True)
        pos = pygame.mouse.get_pos()

        # hide mouse
        if attack_button.draw():
            pygame.mouse.set_visible(False)
            # show sword in place of mouse cursor
            # and chicken.alive == True

            if clicked == True:
                attack = True
                target = bringer

        if potion_button.draw():
            potion = True
            # show number of potions remaining
        draw_text(str(mc.potions), font, white, 325, screen_height - bottom_panel + 30)
        if attack_button.draw():
            attack = True

        # player action
        if game_over == 0:
            if mc.alive == True:
                if current_fighter == 1:
                    action_cooldown += 1
                    if action_cooldown >= action_wait_time:
                        # look for player action
                        # attack
                        if attack == True and target != None:
                            pygame.mixer.Sound.play(attack_sound)
                            mc.attack(target)
                            current_fighter += 1
                            action_cooldown = 0
                            # potion
                        if potion == True:
                            pygame.mixer.Sound.play(item_sound)
                            if mc.potions > 0:
                                # check if the potion would heal the player beyond max health
                                if mc.max_hp - mc.hp > potion_effect:
                                    heal_amount = potion_effect
                                else:
                                    heal_amount = mc.max_hp - mc.hp
                                mc.hp += heal_amount
                                mc.potions -= 1
                                mc.item()
                                current_fighter += 1
                                action_cooldown = 0
        else:
            game_over = -1

        # enemy action
        if current_fighter == 2:
            if bringer.alive == True:
                action_cooldown += 1
                if action_cooldown >= action_wait_time:
                    if (bringer.hp / bringer.max_hp) < 0.5 and bringer.potions > 0:
                        # check if the potion would heal the chicken beyond max health
                        if bringer.max_hp - bringer.hp > potion_effect:
                            heal_amount = potion_effect
                        else:
                            heal_amount = bringer.max_hp - bringer.hp
                        bringer.hp += heal_amount
                        bringer.potions -= 0
                    # attack
                    else:
                        bringer.attack(mc)
                        current_fighter += 1
                        action_cooldown = 0
            else:
                current_fighter += 1

        # if all fighters have had a turn then reset
        if current_fighter > total_fighters:
            current_fighter = 1

        alive_bringer = 0
        if bringer.alive == True:
            alive_bringer += 1
        if bringer.hp <= 0:
            game_over = 1
        if mc.hp <= 0:
            game_over = -1

        # check if game is over
        if game_over != 0:
            pygame.mixer.music.fadeout(1000)
            if game_over == 1:
                screen.blit(victory_img, (525, 250))
            if game_over == -1:
                screen.fill(white)
                troll.draw()
                troll.update()
                screen.blit(defeat_img, (290, 50))

            if next_button.draw():
                if mc.hp < 200:
                    if mc.hp <= 180:
                        mc.hp += 30
                    elif mc.hp >= 180:
                        mc.hp = mc.max_hp
                state = "s4"
                kingsound()
                game_over = 0

            if restart_button.draw():
                state = "menu"
                mainBGM()
                mc.reset()
                chicken.reset()
                golem.reset()
                bringer.reset()
                current_fighter = 1
                game_over = 0


    if state == "s4":
        # draw background
        draw_bg4()
        # draw panel
        draw_panel(king)
        mc_health_bar.draw(mc.hp)
        king_health_bar.draw(king.hp)

        # draw fighter
        mc.draw()
        mc.update()
        king.draw()
        king.update()
        attack = False
        potion = False
        target = None
        # make sure mouse is visible
        pygame.mouse.set_visible(True)
        pos = pygame.mouse.get_pos()

        # hide mouse
        if attack_button.draw():
            pygame.mouse.set_visible(False)
            # show sword in place of mouse cursor
            # and chicken.alive == True

            if clicked == True:
                attack = True
                target = king

        if potion_button.draw():
            potion = True
            # show number of potions remaining
        draw_text(str(mc.potions), font, white, 325, screen_height - bottom_panel + 30)
        if attack_button.draw():
            attack = True

        # player action
        if game_over == 0:
            if mc.alive == True:
                if current_fighter == 1:
                    action_cooldown += 1
                    if action_cooldown >= action_wait_time:
                        # look for player action
                        # attack
                        if attack == True and target != None:
                            pygame.mixer.Sound.play(attack_sound)
                            mc.attack(target)
                            current_fighter += 1
                            action_cooldown = 0
                            # potion
                        if potion == True:
                            pygame.mixer.Sound.play(item_sound)
                            if mc.potions > 0:
                                # check if the potion would heal the player beyond max health
                                if mc.max_hp - mc.hp > potion_effect:
                                    heal_amount = potion_effect
                                else:
                                    heal_amount = mc.max_hp - mc.hp
                                mc.hp += heal_amount
                                mc.potions -= 1
                                mc.item()
                                current_fighter += 1
                                action_cooldown = 0
        else:
            game_over = -1

        # enemy action
        if current_fighter == 2:
            if king.alive == True:
                action_cooldown += 1
                if action_cooldown >= action_wait_time:
                    if (king.hp / king.max_hp) < 0.5 and king.potions > 0:
                        # check if the potion would heal the chicken beyond max health
                        if king.max_hp - king.hp > potion_effect:
                            heal_amount = potion_effect
                        else:
                            heal_amount = king.max_hp - king.hp
                        king.hp += heal_amount
                        king.potions -= 0
                    # attack
                    else:
                        king.attack(mc)
                        current_fighter += 1
                        action_cooldown = 0
            else:
                current_fighter += 1

        # if all fighters have had a turn then reset
        if current_fighter > total_fighters:
            current_fighter = 1

        alive_king = 0
        if king.alive == True:
            alive_king += 1
        if king.hp <= 0:
            game_over = 1
        if mc.hp <= 0:
            game_over = -1

        # check if game is over
        if game_over != 0:
            pygame.mixer.music.fadeout(1000)
            if game_over == 1:
                screen.blit(victory_img, (525, 250))
            if game_over == -1:
                screen.fill(white)
                troll.draw()
                troll.update()
                screen.blit(defeat_img, (290, 50))

            if next_button.draw():
                lastherosound()
                if mc.hp < 200:
                    if mc.hp <= 180:
                        mc.hp += 30
                    elif mc.hp >= 180:
                        mc.hp = mc.max_hp
                state = "s5"
                game_over = 0

            if restart_button.draw():
                state = "menu"
                mainBGM()
                mc.reset()
                chicken.reset()
                golem.reset()
                bringer.reset()
                king.reset()
                current_fighter = 1
                game_over = 0


    if state == "s5":
        # draw background
        draw_bg5()
        # draw panel
        draw_panel(lasthero)
        mc_health_bar.draw(mc.hp)
        lasthero_health_bar.draw(lasthero.hp)

        # draw fighter
        mc.draw()
        mc.update()
        lasthero.draw()
        lasthero.update()
        attack = False
        potion = False
        target = None
        # make sure mouse is visible
        pygame.mouse.set_visible(True)
        pos = pygame.mouse.get_pos()

        # hide mouse
        if attack_button.draw():
            pygame.mouse.set_visible(False)
            # show sword in place of mouse cursor
            # and chicken.alive == True

            if clicked == True:
                attack = True
                target = lasthero

        if potion_button.draw():
            potion = True
            # show number of potions remaining
        draw_text(str(mc.potions), font, white, 325, screen_height - bottom_panel + 30)
        if attack_button.draw():
            attack = True

        # player action
        if game_over == 0:
            if mc.alive == True:
                if current_fighter == 1:
                    action_cooldown += 1
                    if action_cooldown >= action_wait_time:
                        # look for player action
                        # attack
                        if attack == True and target != None:
                            pygame.mixer.Sound.play(attack_sound)
                            mc.attack(target)
                            current_fighter += 1
                            action_cooldown = 0
                            # potion
                        if potion == True:
                            pygame.mixer.Sound.play(item_sound)
                            if mc.potions > 0:
                                # check if the potion would heal the player beyond max health
                                if mc.max_hp - mc.hp > potion_effect:
                                    heal_amount = potion_effect
                                else:
                                    heal_amount = mc.max_hp - mc.hp
                                mc.hp += heal_amount
                                mc.potions -= 1
                                mc.item()
                                current_fighter += 1
                                action_cooldown = 0
        else:
            game_over = -1

        # enemy action
        if current_fighter == 2:
            if lasthero.alive == True:
                action_cooldown += 1
                if action_cooldown >= action_wait_time:
                    if (lasthero.hp / lasthero.max_hp) < 0.5 and lasthero.potions > 0:
                        # check if the potion would heal the chicken beyond max health
                        if lasthero.max_hp - lasthero.hp > potion_effect:
                            heal_amount = potion_effect
                        else:
                            heal_amount = golem.max_hp - golem.hp
                        lasthero.hp += heal_amount
                        lasthero.potions -= 0
                    # attack
                    else:
                        lasthero.attack(mc)
                        current_fighter += 1
                        action_cooldown = 0
            else:
                current_fighter += 1

        # if all fighters have had a turn then reset
        if current_fighter > total_fighters:
            current_fighter = 1

        alive_lasthero = 0
        if lasthero.alive == True:
            alive_lasthero += 1
        if lasthero.hp <= 0:
            game_over = 1
        if mc.hp <= 0:
            game_over = -1

        # check if game is over
        if game_over != 0:
            pygame.mixer.music.fadeout(1000)
            if game_over == 1:
                screen.blit(victory_img, (525, 250))
            if game_over == -1:
                screen.fill(white)
                troll.draw()
                troll.update()
                screen.blit(defeat_img, (290, 50))

            if restart_button.draw():
                state = "menu"
                mainBGM()
                mc.reset()
                chicken.reset()
                golem.reset()
                bringer.reset()
                king.reset()
                lasthero.reset()
                current_fighter = 1
                game_over = 0

    pygame.display.update()

pygame.quit()
