import pygame as pg
pg.init()
SCREEN = pg.display.set_mode((60*10, 60*10))

def animacion():
    ani_der = []
    ani_izq = []
    ani_arr = []
    ani_aba = []
    pag = pg.image.load("sprite.png").convert_alpha() 
    for fil in range(0, 4):
        for col in range(0, 4):
            spr = pg.Rect(40*col, 56*fil, 40, 56) 
            if fil == 0:
                ani_aba.append(pag.subsurface(spr)) 
            if fil == 1:
                ani_izq.append(pag.subsurface(spr))
            if fil == 2:
                ani_der.append(pag.subsurface(spr)) 
            if fil == 3:
                ani_arr.append(pag.subsurface(spr)) 
    return ani_der, ani_izq, ani_arr, ani_aba

ad, ai, ar, ab = animacion()

class jugador(pg.sprite.Sprite):
    def __init__(self, pos):
        pg.sprite.Sprite.__init__(self)
        self.ani_derecha = ad
        self.ani_izquierda = ai
        self.ani_arriba = ar
        self.ani_abajo = ab
        self.index = 0
        self.speed = 4
        self.direction = ""
        self.image = self.ani_derecha[0]
        self.rect = self.image.get_rect()
        self.rect.topleft = pos

    def update(self):
        if self.index > 3:
            self.index = 0
        if self.direction == "DER":
            self.image = self.ani_derecha[self.index]
            self.index += 1
        elif self.direction == "IZQ":
            self.image = self.ani_izquierda[self.index]
            self.index += 1
        elif self.direction == "ARR":
            self.image = self.ani_arriba[self.index]
            self.index += 1
        elif self.direction == "ABJ":
            self.image = self.ani_abajo[self.index]
            self.index += 1
        else:
            if self.direction == "DER_F":
                self.image = self.ani_derecha[0]
            elif self.direction == "IZQ_F":
                self.image = self.ani_izquierda[0]
            elif self.direction == "ARR_F":
                self.image = self.ani_arriba[0]
            elif self.direction == "ABJ_F":
                self.image = self.ani_abajo[0]
        pass

    def hevent(self, key):
        if key[pg.K_a]:
            self.rect.x -= self.speed
            self.direction = "IZQ"
        elif key[pg.K_d]:
            self.rect.x += self.speed
            self.direction = "DER"
        elif key[pg.K_w]:
            self.rect.y -= self.speed
            self.direction = "ARR"
        elif key[pg.K_s]:
            self.rect.y += self.speed
            self.direction = "ABJ"
        else:
            if self.direction == "DER":
                self.direction = "DER_F"
            elif self.direction == "IZQ":
                self.direction = "IZQ_F"
            elif self.direction == "ARR":
                self.direction = "ARR_F"
            elif self.direction == "ABJ":
                self.direction = "ABJ_F"
            else:
                self.direction = ""

# MÓDULO PRINCIPAL
jgd = jugador([180, 220])
g_sprites = pg.sprite.Group()
g_sprites.add(jgd)
FPS = 60
CLOCK = pg.time.Clock()
cerrar = False
while not cerrar:
    CLOCK.tick(FPS)
    pg.display.update()  # Actualiza la pantalla
    SCREEN.fill((23, 125, 73))  # Fondo verde
    g_sprites.draw(SCREEN)
    g_sprites.update()
    key = pg.key.get_pressed()
    jgd.hevent(key)
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            cerrar = True
