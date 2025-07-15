import pygame
from sys import exit
from random import randint


def play_music(game_active,intro_sound,level_sound):
    global current_music
    if game_active:
        next_music = level_sound
    else:
        next_music = intro_sound
    if not pygame.mixer.music.get_busy() or next_music != current_music:
        pygame.mixer.music.stop()
        pygame.mixer.music.load(next_music)
        pygame.mixer.music.set_volume(0.6)
        pygame.mixer.music.play(loops=-1)
        current_music = next_music


def obstacle_movement(obstacle_rect_list):
    global i
    if obstacle_rect_list:
        for obstacle_rect in obstacle_rect_list:
            obstacle_rect.left -= 10
            if obstacle_rect.bottom == 623:
                lizard_animation(obstacle_rect)
                screen.blit(lizard_surface, obstacle_rect)
            elif obstacle_rect.bottom == 423:
                screen.blit(orange_surface, obstacle_rect)
            elif obstacle_rect.bottom == 422:
                screen.blit(diamond_surface, obstacle_rect)
            elif obstacle_rect.bottom == 624:
                chipali_animation(obstacle_rect)
                screen.blit(Chipali_surface, obstacle_rect)            
            if obstacle_rect.left < -150:
                obstacle_rect_list.remove(obstacle_rect)
        return obstacle_rect_list
    else:
        return []


def display_score():
    global no_of_diamonds
    current_time = pygame.time.get_ticks() // 1000 - start_time
    current_time = str(current_time)
    time_surface = test_font_2.render(f'Time {current_time}', False, (255, 255, 255))
    time_rect = time_surface.get_rect(center=(640, 100))
    screen.blit(time_surface, time_rect)
    score_surface = test_font_2.render(f'Score {no_of_diamonds}', False, (255, 255, 255))
    score_rect = score_surface.get_rect(center=(640, 80))
    screen.blit(score_surface, score_rect)

def collision(player_rect, obstacle_rect_list):
    global collision_detected, diamond_index, diamond_surface, player_gravity,no_of_diamonds,current_time,gem_sound
    if obstacle_rect_list:
        for obstacle_rect in obstacle_rect_list:
            if player_rect.colliderect(obstacle_rect) and obstacle_rect.bottom != 422:
                print("Collision detected!")
                collision_detected = True
                return False
            if player_rect.colliderect(obstacle_rect) and obstacle_rect.bottom == 422:
                if not gem_sound.get_num_channels():
                   gem_sound.play()
                no_of_diamonds += 1
                print(f"Diamonds collected: {no_of_diamonds}")
                obstacle_rect_list.remove(obstacle_rect)
                global diamond_index, diamond_surface
                diamond_index = 0
                diamond_surface = diamond_surfaces[diamond_index]
                player_rect.bottom = 635
        return True
    else:
        return True

def player_animation():
    global player_index, player_surface
    if player_rect.bottom < 634:
        player_surface = player_jump  
    else: 
        player_index += 0.1
        if player_index >= len(player_walk): player_index = 0
        player_surface = player_walk[int(player_index)]

def diamond_animation():
    global diamond_index, diamond_surface, diamond_rect

    diamond_index += 0.07
    if diamond_index >= len(diamond_surfaces): diamond_index = 0
    diamond_surface = diamond_surfaces[int(diamond_index)]

def orange_animation():
    global orange_index, orange_surface, orange_rect

    orange_index += 0.1
    if orange_index >= len(orange_fly): orange_index = 0
    orange_surface = orange_fly[int(orange_index)]

def chipali_animation(obstacle_rect):
    global Chipali_index, Chipali_surface, Chipali_rect,obstacle_rect_list
    if obstacle_rect.left<450:
        if not fight_sound.get_num_channels():
                   fight_sound.play(maxtime=500)
        Chipali_index += 0.2
        if Chipali_index >= len(Chipali_walk): Chipali_index = 6
        Chipali_surface = Chipali_walk[int(Chipali_index)]
    else:
        Chipali_index += 0.1
        if Chipali_index >=5: Chipali_index = 0
        Chipali_surface = Chipali_walk[int(Chipali_index)]

def lizard_animation(obstacle_rect):
    global lizard_index, lizard_surface,lizard_rect,obstacle_rect_list
    if obstacle_rect.left<650:
        if not fire_sound.get_num_channels():
                   fire_sound.play(maxtime=1500)
        lizard_index +=0.1
        if lizard_index>=len(lizard_walk): lizard_index=4
        lizard_surface = lizard_walk[int(lizard_index)]
    else:
        lizard_index += 0.1
        if lizard_index >=2: lizard_index = 0 
        lizard_surface = lizard_walk[int(lizard_index)]

# RUN LOVE

pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("RUN LOVE")
clock = pygame.time.Clock() 
game_active = False
collision_detected = False
no_of_diamonds = 0
start_time = 0
current_time = 0
test_font = pygame.font.Font('Assets/ARCADECLASSIC.ttf', 60)
test_font_2=pygame.font.Font('Assets/ARCADECLASSIC.ttf', 30)
test_font_3=pygame.font.Font('Assets/ARCADECLASSIC.ttf', 15)
intro_sound = pygame.mixer.Sound('Assets/intobgm.mp3')
intro_sound.set_volume(0.05)
level_sound = pygame.mixer.Sound('Assets/songbgm1.mp3')
gem_sound = pygame.mixer.Sound('Assets/gemcollect.wav')
jump_sound = pygame.mixer.Sound('Assets/jump.wav')
jump_sound.set_volume(0.3)
fire_sound = pygame.mixer.Sound('Assets/fire.wav')
fire_sound.set_volume(0.6)
fight_sound = pygame.mixer.Sound('Assets/fight.wav')
fight_sound.set_volume(1)
current_music= None

##Background Animation
i=0
sky_surface = pygame.image.load('Assets/nature_5/1.png').convert() # Load the background image
sky_surface = pygame.transform.scale(sky_surface, (1280, 720))
j=0
cloude_surface = pygame.image.load('Assets/nature_5/2.png').convert_alpha() # Load the background image
cloude_surface = pygame.transform.scale(cloude_surface, (1280, 720))
k=0
ground_surface = pygame.image.load('Assets/nature_5/3.png').convert_alpha() # Load the background image
ground_surface = pygame.transform.scale(ground_surface, (1280, 720))
l=0
tree_surface = pygame.image.load('Assets/nature_5/4.png').convert_alpha() # Load the background image
tree_surface = pygame.transform.scale(tree_surface, (1280, 720))

sky_surface_2=pygame.image.load('Assets/nature_3/1.png').convert()
sky_surface_2 = pygame.transform.scale(sky_surface_2, (1280, 720))
mountain_surface_2=pygame.image.load('Assets/nature_3/2.png').convert_alpha()
mountain_surface_2 = pygame.transform.scale(mountain_surface_2, (1280, 720))
ground_surface_2=pygame.image.load('Assets/nature_3/3.png').convert_alpha()
ground_surface_2 = pygame.transform.scale(ground_surface_2, (1280,720))
tress_surface_2=pygame.image.load('Assets/nature_3/4.png').convert_alpha()
tress_surface_2 = pygame.transform.scale(tress_surface_2, (1280, 720))
game_start_surface = pygame.image.load('Assets/Startgame.png').convert_alpha()
game_start_surface = pygame.transform.scale(game_start_surface, (400, 200))
game_over_surface = pygame.image.load('Assets/Gameover.png').convert_alpha()
game_over_surface = pygame.transform.scale(game_over_surface, (400, 200))
#Chipali
Chipali_walk_1 = pygame.image.load('Assets/PNG/lizard/Walk1.png').convert_alpha()
Chipali_walk_1 = pygame.transform.flip(Chipali_walk_1,True,False) # Scale the Chipali walking image
Chipali_walk_1 = pygame.transform.scale(Chipali_walk_1, (100,70))
Chipali_walk_2 = pygame.image.load('Assets/PNG/lizard/Walk2.png').convert_alpha()
Chipali_walk_2 = pygame.transform.flip(Chipali_walk_2,True,False) # Scale the Chipali walking image
Chipali_walk_2 = pygame.transform.scale(Chipali_walk_2, (100, 70))
Chipali_walk_3 = pygame.image.load('Assets/PNG/lizard/Walk3.png').convert_alpha()
Chipali_walk_3 = pygame.transform.flip(Chipali_walk_3,True,False) # Scale the Chipali walking image
Chipali_walk_3 = pygame.transform.scale(Chipali_walk_3, (100, 70))
Chipali_walk_4 = pygame.image.load('Assets/PNG/lizard/Walk4.png').convert_alpha()
Chipali_walk_4 = pygame.transform.flip(Chipali_walk_4,True,False) # Scale the Chipali walking image
Chipali_walk_4 = pygame.transform.scale(Chipali_walk_4, (100, 70))
Chipali_walk_5 = pygame.image.load('Assets/PNG/lizard/Walk5.png').convert_alpha()
Chipali_walk_5 = pygame.transform.flip(Chipali_walk_5,True,False) # Scale the Chipali walking image
Chipali_walk_5 = pygame.transform.scale(Chipali_walk_5, (100, 70))
Chipali_walk_6 = pygame.image.load('Assets/PNG/lizard/Walk6.png').convert_alpha()
Chipali_walk_6 = pygame.transform.flip(Chipali_walk_6,True,False) # Scale the Chipali walking image
Chipali_walk_6 = pygame.transform.scale(Chipali_walk_6, (100, 70))  
Chipali_attack_1 = pygame.image.load('Assets/PNG/lizard/Attack1.png').convert_alpha()
Chipali_attack_1 = pygame.transform.flip(Chipali_attack_1,True,False) # Scale the Chipali attack image
Chipali_attack_1 = pygame.transform.scale(Chipali_attack_1, (100, 70))
Chipali_attack_2 = pygame.image.load('Assets/PNG/lizard/Attack2.png').convert_alpha()
Chipali_attack_2 = pygame.transform.flip(Chipali_attack_2,True,False) # Scale the Chipali attack image
Chipali_attack_2 = pygame.transform.scale(Chipali_attack_2, (100, 70))
Chipali_attack_3 = pygame.image.load('Assets/PNG/lizard/Attack3.png').convert_alpha()
Chipali_attack_3 = pygame.transform.flip(Chipali_attack_3,True,False) # Scale the Chipali attack image
Chipali_attack_3 = pygame.transform.scale(Chipali_attack_3, (100, 70))
Chipali_attack_4 = pygame.image.load('Assets/PNG/lizard/Attack4.png').convert_alpha()
Chipali_attack_4 = pygame.transform.flip(Chipali_attack_4,True,False) # Scale the Chipali attack image
Chipali_attack_4 = pygame.transform.scale(Chipali_attack_4, (100, 70))
Chipali_attack_5 = pygame.image.load('Assets/PNG/lizard/Attack5.png').convert_alpha()
Chipali_attack_5 = pygame.transform.flip(Chipali_attack_5,True,False) # Scale the Chipali attack image
Chipali_attack_5 = pygame.transform.scale(Chipali_attack_5, (100, 70))  
Chipali_walk= [Chipali_walk_1, Chipali_walk_2, Chipali_walk_3, Chipali_walk_4, Chipali_walk_5, Chipali_walk_6, Chipali_attack_1, Chipali_attack_2, Chipali_attack_3, Chipali_attack_4, Chipali_attack_5]
Chipali_index = 0
Chipali_surface = Chipali_walk[Chipali_index]
Chipali_rect = Chipali_surface.get_rect(midbottom=(randint(1280,2280), 624))

# Lizard Animation
lizard_walk_1 = pygame.image.load('Assets/PNG/small_dragon/Walk1.png').convert_alpha()
lizard_walk_1 = pygame.transform.scale(lizard_walk_1, (120, 55))
lizard_walk_2 = pygame.image.load('Assets/PNG/small_dragon/Walk2.png').convert_alpha()
lizard_walk_2 = pygame.transform.scale(lizard_walk_2, (120, 55))
lizard_walk_3 = pygame.image.load('Assets/PNG/small_dragon/Walk1.png').convert_alpha()
lizard_walk_3 = pygame.transform.scale(lizard_walk_3, (120, 55))

lizard_attack_1 = pygame.image.load('Assets/PNG/small_dragon/Attack1.png').convert_alpha()
lizard_attack_1 = pygame.transform.scale(lizard_attack_1, (120, 55))
lizard_attack_2 = pygame.image.load('Assets/PNG/small_dragon/Attack2.png').convert_alpha()
lizard_attack_2 = pygame.transform.scale(lizard_attack_2, (170, 55))
lizard_attack_3 = pygame.image.load('Assets/PNG/small_dragon/Attack3.png').convert_alpha()
lizard_attack_3 = pygame.transform.scale(lizard_attack_3, (170, 55))

lizard_walk=[lizard_walk_1,lizard_walk_2,lizard_walk_3,lizard_attack_1,lizard_attack_2,lizard_attack_3]
lizard_index=0
lizard_surface=lizard_walk[lizard_index]
lizard_rect = lizard_surface.get_rect(midbottom=(randint(1280,2280), 623))

#Orange
orange_fly_1 = pygame.image.load('Assets/orange.png').convert_alpha()
orange_fly_1 = pygame.transform.scale(orange_fly_1, (97, 93))
orange_fly_2 = pygame.image.load('Assets/orange2.png').convert_alpha()
orange_fly_2 = pygame.transform.scale(orange_fly_2, (98, 97))
orange_fly=[orange_fly_1, orange_fly_2]
orange_index = 0
orange_surface = orange_fly[orange_index]
orange_rect = orange_surface.get_rect(midbottom=(randint(1280,2280), 423)) 

#Diamond
diamond_surface_1 = pygame.image.load('Assets/PNG/Assets_shadow/Violet_crystal1.png').convert_alpha()
diamond_surface_1 = pygame.transform.scale(diamond_surface_1, (100, 100))
diamond_surface_2 = pygame.image.load('Assets/PNG/Assets_shadow/Green_crystal1.png').convert_alpha()
diamond_surface_2 = pygame.transform.scale(diamond_surface_2, (100, 100))
diamond_surface_3 = pygame.image.load('Assets/PNG/Assets_shadow/White_crystal1.png').convert_alpha()
diamond_surface_3 = pygame.transform.scale(diamond_surface_3, (100, 100))
diamond_surfaces=[diamond_surface_1, diamond_surface_2, diamond_surface_3]
diamond_index = 0
diamond_surface = diamond_surfaces[diamond_index]
diamond_rect = diamond_surface.get_rect(midbottom=(randint(1280,2280), 422))


#Player 
player_surface_1 = pygame.image.load('Assets/Player1.png').convert_alpha()
player_surface_1 = pygame.transform.scale(player_surface_1, (80,150))
player_surface_2 = pygame.image.load('Assets/Player2.png').convert_alpha()
player_surface_2 = pygame.transform.scale(player_surface_2, (85,150))
player_walk = [player_surface_1, player_surface_2]
player_index = 0
player_surface = player_walk[player_index]
player_jump = pygame.image.load('Assets/jump.png').convert_alpha()
player_jump = pygame.transform.scale(player_jump, (80,120))
player_rect = player_surface.get_rect(midbottom=(150,635)) 
player_gravity = 0 

#Timer
obstacle_timer = pygame.USEREVENT + 1 
pygame.time.set_timer(obstacle_timer, 1500)
obstacle_rect_list=[]

while True:
    for event in pygame.event.get(): 
        if event.type == pygame.QUIT: 
            pygame.quit()
            exit() # Exit the program
        if game_active: # If the game is active
            if event.type == pygame.KEYDOWN: # If a key is pressed
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                if event.key == pygame.K_SPACE and player_rect.bottom >= 635:
                    player_gravity = -28.76
                    if not jump_sound.get_num_channels():
                        jump_sound.play()
        else:
            if event.type == pygame.KEYDOWN: 
                if event.key == pygame.K_SPACE:
                    game_active = True
                    start_time = pygame.time.get_ticks() // 1000
                    no_of_diamonds = 0
                    collision_detected = False
                    obstacle_rect_list.clear()
                    player_rect.midbottom = (150, 635)
        
        if event.type == obstacle_timer and game_active:
            m=randint(0,3)
            if m == 0:
                obstacle_rect_list.append(lizard_rect.copy())
            elif m == 1:
                obstacle_rect_list.append(orange_rect.copy())
            elif m == 2:
                obstacle_rect_list.append(diamond_rect.copy())
            elif m == 3:
                obstacle_rect_list.append(Chipali_rect.copy())
    play_music(game_active,'Assets/intobgm.mp3','Assets/songbgm1.mp3')  



    if game_active:
        screen.blit(sky_surface, (i, 0))
        screen.blit(sky_surface,(i+1280, 0))
        screen.blit(cloude_surface, (j, 0))
        screen.blit(cloude_surface, (j + 1280, 0))
        screen.blit(ground_surface, (k, 0))
        screen.blit(ground_surface, (k+1280, 0))
        screen.blit(tree_surface, (l, 0))
        screen.blit(tree_surface, (l+1280, 0))
        i -= 0.1
        j-=0.1
        k-=0.3
        l-=0.5
        if i <= -1280:
            i = 0   
        if j <= -1280:
            j = 0  
        if k <= -1280:
            k = 0  
        if l <= -1280: 
            l = 0                      
        display_score()
        obstacle_rect_list = obstacle_movement(obstacle_rect_list)
        game_active = collision(player_rect, obstacle_rect_list)
        orange_animation()
        diamond_animation()
        player_gravity += 1.5
        player_rect.y += player_gravity
        if player_rect.bottom >= 635:
            player_rect.bottom = 635  
        player_animation()
        screen.blit(player_surface,player_rect)
    else:
        #if not intro_sound.get_num_channels():
         #   intro_sound.play(loops=-1)
        screen.blit(sky_surface_2, (i, 0))
        screen.blit(sky_surface_2,(i+1280, 0))
        screen.blit(mountain_surface_2, (j, 0))
        screen.blit(mountain_surface_2, (j + 1280, 0))
        screen.blit(ground_surface_2, (k, 0))
        screen.blit(ground_surface_2, (k+1280, 0))
        screen.blit(tress_surface_2, (l, 0))
        screen.blit(tress_surface_2, (l+1280, 0))
        i -= 0.1
        j-=0.1
        k-=0.3
        l-=0.5
        if i <= -1280:
            i = 0   
        if j <= -1280:
            j = 0  
        if k <= -1280:
            k = 0  
        if l <= -1280: 
            l = 0  
        if collision_detected:
            screen.blit(game_over_surface, (440, 260))
            text_surface = test_font_2.render('You played very well', False, (255, 255, 255))
            text_rect = text_surface.get_rect(center=(640, 500))
            screen.blit(text_surface, text_rect)
            text_surface_2 = test_font_2.render(f'You collected {no_of_diamonds} gems', False, (255, 255, 255))
            text_rect_2 = text_surface_2.get_rect(center=(640, 550))
            screen.blit(text_surface_2, text_rect_2)
            text_surface_3 = test_font_3.render(f'You were {10-no_of_diamonds} gems away from victory', False, (255, 255, 255))
            text_rect_3 = text_surface_3.get_rect(center=(640, 580))
            screen.blit(text_surface_3, text_rect_3)
        else:
            screen.blit(game_start_surface, (440, 260))
            text_surface = test_font.render('Press Space to Start', False, (255, 255, 255))
            text_rect = text_surface.get_rect(center=(640, 500))
            screen.blit(text_surface, text_rect)
            text_surface_2= test_font_2.render('Collect 10 gems or survive 50 sec to win', False, (255, 255, 255))
            text_rect_2 = text_surface_2.get_rect(center=(640, 550))
            screen.blit(text_surface_2, text_rect_2)
            text_surface_3= test_font_3.render('Made with love for you', False, (255, 176, 165))
            text_rect_3 = text_surface_3.get_rect(center=(1200, 700))
            screen.blit(text_surface_3, text_rect_3)



    pygame.display.update() # Update the display
    clock.tick(60) # Limit the frame rate to 60 FPS




