import pygame as pg

pg.init()
SCREEN = pg.display.set_mode((600, 600))
pg.display.set_caption("Juego de Laberintos con Sprite")

# Inicializar el mezclador de sonido
pg.mixer.init()
pg.mixer.music.load("sawOriginal.mp3")  # Cargar el archivo de música
pg.mixer.music.play(-1)  # Reproducir la música en bucle


# Colores
VERDE = (23, 125, 73)
NEGRO = (0, 0, 0)
SALIDA_COLOR = (255, 0, 0)  

TILE_SIZE = 60

# Laberintos por nivel
laberintos = [
    # Nivel 1 - Fácil
    [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 0, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 1, 0, 1],
        [1, 0, 1, 1, 1, 1, 0, 1, 0, 1],
        [1, 0, 0, 0, 0, 1, 0, 0, 0, 1],
        [1, 1, 1, 1, 0, 1, 1, 1, 0, 1],
        [1, 0, 0, 1, 0, 0, 0, 1, 0, 1],
        [1, 0, 1, 1, 1, 1, 0, 0, 2, 1],  
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    ],
    # Nivel 2 - Intermedio
    [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1, 0, 1, 0, 0, 1],
        [1, 0, 1, 0, 1, 0, 1, 1, 0, 1],
        [1, 0, 1, 0, 1, 0, 0, 1, 0, 1],
        [1, 0, 1, 1, 1, 1, 0, 1, 0, 1],
        [1, 0, 0, 0, 0, 1, 0, 1, 0, 1],
        [1, 1, 1, 1, 0, 1, 0, 0, 0, 1],
        [1, 0, 0, 1, 0, 0, 0, 1, 0, 1],
        [1, 0, 1, 1, 1, 1, 0, 0, 2, 1],  
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    ],
    # Nivel 3 - Difícil
    [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 1, 0, 0, 1, 0, 0, 1],
        [1, 0, 1, 1, 0, 1, 1, 1, 0, 1],
        [1, 0, 1, 0, 0, 0, 0, 1, 0, 1],
        [1, 0, 1, 1, 1, 1, 0, 1, 0, 1],
        [1, 0, 0, 0, 0, 1, 0, 0, 0, 1],
        [1, 1, 1, 1, 0, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 2, 1], 
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    ],
    # Nivel 4 - Muy difícil
    [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1, 1, 0, 0, 0, 1],
        [1, 0, 1, 0, 1, 0, 0, 1, 0, 1],
        [1, 0, 1, 0, 0, 0, 0, 1, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 1, 0, 1],
        [1, 0, 1, 1, 0, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 2, 1], 
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    ],
]


# Clase Jugador con sprites animados
class Jugador(pg.sprite.Sprite):
    def __init__(self, pos, ad, ai, ar, ab):
        super().__init__()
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

    def update(self, walls):
        keys = pg.key.get_pressed()
        dx = dy = 0

        if keys[pg.K_w]:
            dy = -self.speed
            self.direction = "ARR"
        if keys[pg.K_s]:
            dy = self.speed
            self.direction = "ABJ"
        if keys[pg.K_a]:
            dx = -self.speed
            self.direction = "IZQ"
        if keys[pg.K_d]:
            dx = self.speed
            self.direction = "DER"

        self.rect.x += dx
        self.collide(dx, 0, walls)

        self.rect.y += dy
        self.collide(0, dy, walls)

        if self.direction == "DER":
            self.image = self.ani_derecha[self.index]
        elif self.direction == "IZQ":
            self.image = self.ani_izquierda[self.index]
        elif self.direction == "ARR":
            self.image = self.ani_arriba[self.index]
        elif self.direction == "ABJ":
            self.image = self.ani_abajo[self.index]

        self.index += 1
        if self.index >= 4:
            self.index = 0

    def collide(self, dx, dy, walls):
        for wall in walls:
            if self.rect.colliderect(wall.rect):
                if dx > 0:  # Colisión yendo a la derecha
                    self.rect.right = wall.rect.left
                if dx < 0:  # Colisión yendo a la izquierda
                    self.rect.left = wall.rect.right
                if dy > 0:  # Colisión yendo hacia abajo
                    self.rect.bottom = wall.rect.top
                if dy < 0:  # Colisión yendo hacia arriba
                    self.rect.top = wall.rect.bottom

# Clase Pared
class Pared(pg.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pg.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(NEGRO)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

# Clase Salida
class Salida(pg.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pg.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(SALIDA_COLOR)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

# Función para crear el nivel
# Función para crear el nivel
def crear_nivel(laberinto):
    paredes = pg.sprite.Group()
    salida = None
    for fila_idx, fila in enumerate(laberinto):
        for col_idx, tile in enumerate(fila):
            x = col_idx * TILE_SIZE
            y = fila_idx * TILE_SIZE
            if tile == 1:
                pared = Pared(x, y)
                paredes.add(pared)
            elif tile == 2:  # Donde hay un 2, colocamos la salida
                salida = Salida(x, y)
    return paredes, salida

# Animación del personaje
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

# Variables del juego
nivel_actual = 0
jgd = Jugador([60, 60], ad, ai, ar, ab)
g_sprites = pg.sprite.Group(jgd)
paredes, salida = crear_nivel(laberintos[nivel_actual])
FPS = 60
CLOCK = pg.time.Clock()

# Fuente para el mensaje final
pg.font.init()
fuente = pg.font.SysFont('Arial', 50)

# Bucle principal
cerrar = False
win = False  # Variable para controlar el mensaje de "YOU WIN"
while not cerrar:
    CLOCK.tick(FPS)
    
    for event in pg.event.get():
        if event.type == pg.QUIT:
            cerrar = True
    
    # Dibujar el nivel o el mensaje final
    if not win:
        SCREEN.fill(VERDE)
        g_sprites.update(paredes)
        paredes.draw(SCREEN)
        g_sprites.draw(SCREEN)

        if salida and jgd.rect.colliderect(salida.rect):
            nivel_actual += 1
            if nivel_actual >= len(laberintos):
                win = True  # Activar la pantalla de victoria
            else:
                paredes, salida = crear_nivel(laberintos[nivel_actual])
                jgd.rect.topleft = [60, 60]  # Reposicionar el jugador
    else:
        # Pantalla de victoria
        SCREEN.fill(VERDE)  # Fondo
        mensaje = fuente.render('CODIGO: 269', True, (255, 255, 255))  # Texto en blanco
        SCREEN.blit(mensaje, (150, 250))  # Posicionar el mensaje en pantalla

    pg.display.update()

pg.quit()

