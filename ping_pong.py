from pygame import *


#Начальные параметры
width, heigh = 700, 500
window = display.set_mode((width, heigh))
background = transform.scale(image.load("Голубой фон.jpg"), (width, heigh))
display.set_caption('Пинг-понг')
fps = 60
clock = time.Clock()


#Классы
class Plathorm(sprite.Sprite):
    def __init__(self, x_cor, y_cor, image, size_x, size_y, enemy):
        super().__init__()
        self.image = transform.scale(image.load(image), (size_x, size_y))
        self.rect = self.image.get_rect()
        self.rect.x = x_cor
        self.rect.y = y_cor
        self.enemy = enemy

    def moving(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y >= 0 and not self.enemy:
            rect.y += 6
        if keys[K_s] and self.rect.y <= 500 and not self.enemy:
            rect.y -= 6
        if keys[K_UP] and self.rect.y <= 0 and self.enemy:
            rect.y += 6
        if keys[K_DOWN] and self.rect.y <= 500 and self.enemy:
            rect.y -= 6

#Игровой цикл
game = 1 
while game:
    for e in event.get():
        if e.type == QUIT:
            game = 0

    window.blit(background, (0, 0))
    display.update()
    clock.tick(fps)
    