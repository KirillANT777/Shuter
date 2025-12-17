#Создай собственный Шутер!
from random import randint
from time import time as timer
from pygame import *

w = 1600
h = 900

window = display.set_mode((w, h))
display.set_caption("Шутер")
background = transform.scale(image.load("pic_fon.jpg"), (w, h))

game = True
finish = False

clock = time.Clock()

mixer.init()    #инициация модуля музыки
mixer.music.load("space.ogg") #загрузка фоновой музыки по названию файла
mixer.music.set_volume(0.05)    #установка уровня громкости фоновой музыки
mixer.music.play()  #запуск фоновой музыки
fire = mixer.Sound("fire.ogg")
fire.set_volume(0.10)

font.init()
font1 = font.SysFont("Arial", w // 23)
lost = 0
score = 0

font2 = font.SysFont("Arial", w // 11)

kick = mixer.Sound("fire.ogg")  #создание экземпляра класса для звука в игре

class GameSprite(sprite.Sprite):
    def __init__(self, player_imaige, player_x, player_y, player_speed, player_w, player_h):
        super().__init__()
        self.image = transform.scale(image.load(player_imaige), (player_w, player_h))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):    #метод отрисовки спрайтов
        window.blit(self.image, (self.rect.x, self.rect.y))
    
class Player(GameSprite):
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_d] and self.rect.x < w * 0.9125:
            self.rect.x += self.speed
        if keys_pressed[K_a] and self.rect.x > 0:
            self.rect.x -= self.speed
    def faer(self):
        balos.add(Bullet("bullet.png", self.rect.centerx - w // 320, self.rect.top, h // 18, w // 160, h // 60))
        fire.play()

class Enomy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > h:
            self.rect.y = 0
            self.rect.x = randint(0,w * 0.9375)
            lost += 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y <= 0:
            self.kill()

class Asteroid(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y > h:
            self.rect.y = 0
            self.rect.x = randint(0,h * 0.9375)

enomys = sprite.Group()
balos = sprite.Group()
asteroids = sprite.Group()

player = Player("rocket.png", w * 0.45625, h // 1.28, w // 80, w // 22.85, h // 9)

for i in range(5):
    enomys.add(Enomy("ufo.png", randint(0, h * 0.9375), 0, randint(1, h // 180), w // 11.42, h // 12.85))

for i in range(2):
    asteroids.add(Asteroid("asteroid.png", randint(0, h * 0.9375), 0, randint(1, h // 300), w // 16, h // 12.85))

num_fire = 0
rele_time = False

while game:
    window.blit(background, (0, 0))
    text_lose = font1.render("Пропущено: " + str(lost), 1, (255, 255, 255))
    window.blit(text_lose, (w // 160, h // 9))
    text_score = font1.render("Уничтожено: " + str(score), 1, (255, 255, 255))
    window.blit(text_score, (w // 160, h // 30))
    for e in event.get():
        if e.type == QUIT:
            game = False
        if e.type == KEYDOWN:
            if e.key == K_SPACE and not finish:
                if num_fire < 5 and not rele_time:
                    player.faer()
                    num_fire += 1
                if num_fire >= 5 and not rele_time:
                    rele_time = True
                    start = timer()
    if rele_time:
        cure = timer()
        if cure - start < 3:
            text_rele = font1.render("Перезарядка подождите", 1, (255, 0, 0))
            window.blit(text_rele, (w // 3.26, h // 1.12))
        else:
            num_fire = 0
            rele_time = False
    if not finish:
        spriate_list = sprite.groupcollide(enomys, balos, True, True)
        for i in spriate_list:
            score += 1
            enomys.add(Enomy("ufo.png", randint(0, 1500), 0, randint(1, 7), w // 11.42, h // 12.85))
        player.update()    
        enomys.update()
        balos.update()
        asteroids.update()

    balos.draw(window)
    enomys.draw(window)
    asteroids.draw(window)
    player.reset()

    if score >= 10:
        finish = True
        text_wine = font2.render("Победа", 1, (200, 50, 50))
        window.blit(text_wine, (600, 380))
    if lost >= 3 or sprite.spritecollide(player, enomys, False) or sprite.spritecollide(player, asteroids, False):
        finish = True
        text_wine = font2.render("Проигрыш", 1, (200, 50, 50))
        window.blit(text_wine, (600, 380))

    display.update()
    time.delay(30)