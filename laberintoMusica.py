import pygame as pg

pg.init()
SCREEN = pg.display.set_mode((600, 600))
pg.display.set_caption("Juego de Laberintos con Sprite")

# Colores
VERDE = (23, 125, 73)
NEGRO = (0, 0, 0)
SALIDA_COLOR = (255, 0, 0)

TILE_SIZE = 60

# Iniciar el módulo de mezcla de sonido
pg.mixer.init()

# Cargar la música de fondo
pg.mixer.music.load("musica_fondo.mp3")  # Reemplaza "musica_fondo.mp3" con el nombre de tu archivo
pg.mixer.music.play(-1)  # Reproducir en bucle

# El resto del código...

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
