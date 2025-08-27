# IMPORT
x = 200
y = 60
import os
os.environ["SDL_VIDEO_WINDOW_POS"] = f'{x},{y}'
import pygame
import pgzero
import pgzrun
from pgzero.actor import Actor
from pgzero.clock import clock
# import pygame.mixer

screen: pgzero.screen.Screen

# CONSTANTE
WIDTH = 800
HEIGHT = 600
GROUND = 500

# VARIABLES
game_state = 'start'
gravity = 1
velocity_y = 0
is_grounded = True
menu_open = False

menu_content = []
plant4 = Actor('plant4', anchor=['center','bottom'])
menu_content.append(plant4)

# ACTOR DIVERS
back_start = Actor('back_start',anchor=['center','center'])
back0 = Actor('back0' ,anchor=['center','center'])
menu_player =Actor('menu_player',anchor=['center','center'])
back_tea = Actor('back_tea',anchor=['center','center'])
end = Actor('end' ,anchor=['center','center'])
cup_tea = Actor('cup_tea' ,anchor=['center','center'])

# PLAYER
player = Actor('player',anchor=['center','bottom'])
player.x = 50 
player.y = GROUND
player_right = False
player_left = False
player_up = False
player_down = False
player_collect = False

# BOUTONS
bouton_menu = Actor('bouton_menu', anchor=['center','center'])
bouton_menu.x = 725
bouton_menu.y = 525

bouton_ramasser = Actor('bouton_ramasser', anchor=['center','center'])
bouton_ramasser.x = 725
bouton_ramasser.y = 550

bouton_tisane = Actor('bouton_tisane', anchor=['center','center'])
bouton_tisane.x = 725
bouton_tisane.y = 590

# bouton fermer n'existe pas, il est directement integre au menu.

# BLOCKS
blocks = []

block = Actor('block', anchor=['center','top'])
block.x = 200
block.y = 300
blocks.append(block)

block1 = Actor('block1', anchor=['center','top'])
block1.x = 350
block1.y = 350
blocks.append(block1)

block2 = Actor('block2', anchor=['center','top'])
block2.x = 500
block2.y = 400
blocks.append(block2)

block_memo = None

# PLANTS
plants = []

plant0 = Actor('plant0', anchor=['center','bottom'])
plant0.x = 350
plant0.y = GROUND
plants.append(plant0)
plant0.show = True

plant1 = Actor('plant1', anchor=['center','bottom'])
plant1.x = 200
plant1.y = 300
plants.append(plant1)

plant2 = Actor('plant2', anchor=['center','bottom'])
plant2.x = 350
plant2.y = 350
plants.append(plant2)

plant3 = Actor('plant3', anchor=['center','bottom'])
plant3.x = 500
plant3.y = 400
plants.append(plant3)

plant_descriptions = {
    'plant0': 'Froeur Dex, la considérait comme un\n porte-bonheur puissant',
    'plant1': 'Elle constitue une excellente base pour\n la tisane.',
    'plant2': 'Elle a des vertus relaxantes.',
    'plant3': 'Allier de la digestion.',
    'plant4': 'Elles sont adorés des oiseaux.'
}

# DRAW
def draw():
    if game_state == 'start':
        draw_start()
    if game_state == 'game':
        draw_game()
        draw_blocks()
        draw_plants()
        draw_bouton_ramasser()
        draw_player()
    if game_state == 'menu':
        draw_menu()
    if game_state == 'tea':
        draw_cup_tea()
    if game_state == 'end':
        draw_end()


def draw_start():
    screen.clear()
    back_start.draw()
    

def draw_game():    
    screen.clear()
    back0.draw()
    bouton_menu.draw()

def draw_blocks():
    for block in blocks:
        block.draw()

def draw_plants():
    for plant in plants:
        plant.draw()

def draw_bouton_ramasser():
    for plant in plants:
        if plant.colliderect(player):
            bouton_ramasser.draw()

def draw_player():
    player.draw()

def draw_menu():
    offset = 10
    screen.clear()
    menu_player.draw()
    for item in menu_content:
        item._surf = pygame.transform.scale(item._surf, (60,60))
        item.x = 60
        item.y = 100 + offset
        offset += 70
        item.draw()

        screen.draw.text("Menu",(200,50), fontsize=30, color="white")
        description = plant_descriptions.get(item.image)
        screen.draw.text(description, (item.x + 65, item.y ), fontsize=20, color="white")
    
    if len(menu_content) >= 3:
        bouton_tisane.draw()

def draw_cup_tea():
    global game_state
    
    screen.clear()
    back_tea.draw()
    cup_tea._surf = pygame.transform.scale(cup_tea._surf, (200,200))
    cup_tea.x = 325
    cup_tea.y = 365
    cup_tea.draw()
    # sounds.sound_win.play()
    clock.schedule(draw_end,3.0)

def draw_end():
    global game_state
    game_state = 'end'
    screen.clear()
    end.draw()



# UPDATE
def update(dt):
    global game_state

    if game_state == 'start':
        update_start(dt)
    if game_state == 'game':
        update_game(dt)
    if game_state == 'menu':
        update_menu(dt)
    if game_state == 'end':
        update_end(dt)

def update_start(dt):
    sounds.sound_start.play(-1)

def update_menu(dt):
    pass

def update_game(dt):
    sounds.sound_start.stop()
    sounds.sound_game.play(-1)
    global gravity, velocity_y, is_grounded

    if player_right == True:
        player.x += 180 * dt 
    if player_left == True:
        player.x -= 180 * dt 
    if player_up == True and is_grounded:
        velocity_y = -15
        is_grounded = False
    if not is_grounded: 
        player.y += velocity_y
        velocity_y += gravity
    if player.y > GROUND:
        velocity_y = 0
        player.y = GROUND
        is_grounded =True

    collisions()

def update_end(dt):
    sounds.sound_game.stop()
    sounds.sound_end.play(-1)

# COLLISIONS
def collisions():
    global gravity, velocity_y, is_grounded, block_memo, player_collect

    for block in blocks:
        if block.colliderect(player):
            if abs(block.midtop[1] - player.midbottom[1]) < abs(velocity_y):
                if block.topleft < player.bottomright and block.topright > player.bottomleft:
                    is_grounded = block.midtop[1]
                    velocity_y = 0
                    block_memo = block
    
    if block_memo:
        if not block_memo.colliderect(player):
            is_grounded = False
            block_memo = None

    if player.x <= 0:
        player.x = 0
    elif player.x >= 800:
        player.x = 800


    for plant in plants:
        if plant.colliderect(player):
            if player_collect:
                sounds.sound_collect.play()
                menu_content.append(plant)
                plants.remove(plant)

# KEYS
def on_key_down(key):
    global player_right, player_left, player_up, player_collect, game_state, menu_content

    if key == key.RETURN:
        game_state = 'game'
    if key == key.RIGHT:
        player_right = True
    if key == key.LEFT:
        player_left = True
    if key == key.UP:
        player_up = True
    if key == key.E:
        player_collect = True
    if key == key.M:
        game_state = 'menu'
    if key == key.F:
        game_state = 'game'
    if key == key.T and game_state == 'menu':
        if len(menu_content) >= 3 and game_state != 'end' and game_state != 'tea':
            sounds.sound_tea.play()
            game_state = 'tea'



def on_key_up(key):
    global player_right, player_left, player_up, player_collect
    
    if key == key.RIGHT:
        player_right = False
    if key == key.LEFT:
        player_left = False
    if key == key.UP:
        player_up = False
    if key == key.E:
        player_collect = False

# ANIMATIONS
player_animation_index = 0
tea_animation_index = 0

def player_animation():
    global player_animation_index, player_right,player_left, player_up, game_state, tea_animation_index
    table_right =  ['walk_right0','walk_right1', 'walk_right2']
    table_left =  ['walk_left0','walk_left1', 'walk_left2']
    table_tea = ['cup_tea0','cup_tea1']

    if game_state == 'tea':
        cup_tea.image = table_tea[tea_animation_index]
        tea_animation_index+=1
        if tea_animation_index >= len(table_tea):
            tea_animation_index = 0

    if player_right:
        player.image = table_right[player_animation_index]
        player_animation_index += 1
        if player_animation_index >= len(table_right):
            player_animation_index = 0

    elif player_left:
        player.image = table_left[player_animation_index]
        player_animation_index += 1
        if player_animation_index >= len(table_left):
            player_animation_index = 0
    else:
        player.image = 'player'

clock.schedule_interval(player_animation, 1/6)



pgzrun.go()
