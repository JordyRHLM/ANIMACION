import pygame

# Inicializar pygame
pygame.init()

# Configurar la pantalla
screen = pygame.display.set_mode((400, 600))
clock = pygame.time.Clock()

# Clase Pelota usando un Sprite
class Ball(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        super().__init__()
        self.original_radius = radius
        self.radius = radius
        self.image = pygame.Surface((self.radius * 2, self.radius * 2), pygame.SRCALPHA)
        self.rect = self.image.get_rect(center=(x, y))
        self.velocity_y = 10
        self.gravity = 0.5
        self.x = x
        self.y = y
        self.stretch_x = 1
        self.stretch_y = 1

    def update(self):
        # Actualizar la posición de la pelota
        self.y += self.velocity_y
        self.velocity_y += self.gravity

        # Estiramiento según la velocidad
        if self.y + self.radius >= 600:  # Si la pelota toca el suelo
            self.y = 600 - self.radius
            self.velocity_y = -self.velocity_y * 0.9  # Rebote con pérdida de energía
            self.stretch_y = 0.3  # Aplastar significativamente (más comprimido)
            self.stretch_x = 2.0  # Estirar mucho en horizontal
        else:
            # Si está en el aire, ajustar el estiramiento
            self.stretch_x = 1
            self.stretch_y = 1 + min(0.5, abs(self.velocity_y) / 20)  # Estirarse al caer
        
        # Restablecer el tamaño si está subiendo
        if self.velocity_y < 0:
            self.stretch_y = 1 + min(0.2, abs(self.velocity_y) / 20)
            self.stretch_x = 1

        # Dibujar la pelota con su estiramiento actual
        self.image = pygame.Surface((self.original_radius * 2 * self.stretch_x, 
                                     self.original_radius * 2 * self.stretch_y), pygame.SRCALPHA)
        pygame.draw.ellipse(self.image, (255, 0, 0), self.image.get_rect())

        # Actualizar la posición del sprite
        self.rect = self.image.get_rect(center=(self.x, self.y))

# Crear un grupo de sprites
ball = Ball(200, 300, 50)
sprites = pygame.sprite.Group()
sprites.add(ball)

# Loop principal
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Actualizar y dibujar todos los sprites
    sprites.update()
    
    screen.fill((255, 255, 255))  # Limpiar pantalla
    sprites.draw(screen)          # Dibujar todos los sprites
    pygame.display.flip()

    # Controlar la velocidad de actualización
    clock.tick(60)

pygame.quit()
