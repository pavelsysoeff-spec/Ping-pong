#Создай собственный Шутер!
from pygame import *
from random import randint

#музыка
# mixer.init()
# mixer.music.load('space.ogg')
# mixer.music.set_volume(0.1)
# mixer.music.play()
# fire_sound = mixer.Sound('fire.ogg')


#окно
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption('Ping-pong')
background = transform.scale(image.load('игровое поле.jpg'), (win_width, win_height))

points_right = 0
points_left = 0
game = True
finish = True
font.init()
font1 = font.SysFont('Arial', 70)
font2 = font.SysFont('Arial', 40)

#класс  
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update_left(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed 
        if keys[K_s] and self.rect.y < win_height - 80:
            self.rect.y += self.speed
    def update_right(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed 
        if keys[K_DOWN] and self.rect.y < win_height - 80:
            self.rect.y += self.speed

wait = 0

class Boll(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__(player_image, player_x, player_y, size_x, size_y, player_speed)
        self.speed_x = self.speed
        self.speed_y = self.speed
    def update(self):
        global wait
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        if self.rect.y == 0 or self.rect.y == 480:
            self.speed_y *= -1
        if wait == 0:
            if sprite.collide_rect(self, rockett_left) or sprite.collide_rect(self, rockett_right):
                wait = 60 
                self.speed_x *= -1
class Button():
    def __init__(self, x=0, y=0, width=10, height=10, color=None):
        self.rect = Rect(x, y, width, height) #создать прямоугольник в точке x, y
        self.fill_color = color

    def draw(self, shift_x=0, shift_y=0):
        draw.rect(window, self.fill_color, self.rect) 
        window.blit(self.image, (self.rect.x + shift_x, self.rect.y + shift_y))

    def collidepoint(self, x, y):
        return self.rect.collidepoint(x, y)
    
    def set_text(self, text, fsize=12, text_color=(0,0,0)):
        self.image = font.SysFont('verdana', fsize).render(text, True, text_color)


rockett_left = Player('левая.png', 20, 200, 50, 100, 10)
rockett_right = Player('правая.png', 630, 200, 50, 100, 10)
boll = Boll('мяч.png', 340, 240, 20, 20, 8)

button_start = Button(250, 300, 200, 70, (50, 255, 50))


while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        if e.type == MOUSEBUTTONDOWN and e.button == 1:
            x, y = e.pos
            if button_start.collidepoint(x, y):
                finish = False
                points_left = 0
                points_right = 0
    window.blit(background, (0, 0))
    if finish:
        if points_right >= 3 or points_left >= 3:
            button_start.set_text('Restart', 50, (0, 0, 0))
            button_start.draw(10, 5)
        else:
            button_start.set_text('Start', 50, (0, 0, 0))
            button_start.draw(30, 5)
        
    if not finish:
        rockett_left.reset()
        rockett_right.reset()
        boll.reset()
        text_lost = font2.render(str(points_left) + ':' + str(points_right), 1, (255, 255, 255))
        window.blit(text_lost, (328, 10))
        rockett_left.update_left()
        rockett_right.update_right()
        boll.update()
        if wait != 0:
            wait -= 1
        if boll.rect.x < 0:
            boll.rect.x = 340
            boll.rect.y = 240
            boll.speed_x *= -1
            points_right += 1
        if boll.rect.x > 680:
            boll.rect.x = 340
            boll.rect.y = 240
            boll.speed_x *= -1
            points_left += 1
    
    if points_right >= 3:
        win = font1.render('Right WIN', 1, (0, 0, 255))
        window.blit(win, (210, 200))
        finish = True
    if points_left >= 3:
        win = font1.render('Left WIN', 1, (255, 0, 0))
        window.blit(win, (245, 200))
        finish = True
    display.update()
    time.delay(50) 
    

        