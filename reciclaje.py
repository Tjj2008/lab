import pygame
import random
import sys


pygame.init()

ANCHO, ALTO = 800, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Atrapa los Reciclables ♻️")

BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
VERDE = (100, 200, 100)
ROJO = (220, 50, 50)


fondo = pygame.image.load("fondo.jpg")
contenedor_img = pygame.image.load("tacho.png")
reciclable_img = pygame.image.load("vaso.png")
contaminante_img = pygame.image.load("contaminante.png")

contenedor_img = pygame.transform.scale(contenedor_img, (100, 80))
reciclable_img = pygame.transform.scale(reciclable_img, (50, 50))
contaminante_img = pygame.transform.scale(contaminante_img, (50, 50))

fuente = pygame.font.Font(None, 48)
fuente_grande = pygame.font.Font(None, 72)

try:
    punto_sonido = pygame.mixer.Sound("punto.wav")
except:
    punto_sonido = None


contenedor_x = ANCHO // 2 - 50
contenedor_y = ALTO - 100
velocidad = 7

obj_x = random.randint(0, ANCHO - 50)
obj_y = -50
obj_velocidad = 6
es_reciclable = True


puntos = 0
vidas = 3


clock = pygame.time.Clock()


while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT] and contenedor_x > 0:
        contenedor_x -= velocidad
    if teclas[pygame.K_RIGHT] and contenedor_x < ANCHO - 100:
        contenedor_x += velocidad

 
    obj_y += obj_velocidad

    
    if obj_y > ALTO:
        obj_y = -50
        obj_x = random.randint(0, ANCHO - 50)
        es_reciclable = random.choice([True, False])


    cont_rect = pygame.Rect(contenedor_x, contenedor_y, 100, 80)
    obj_rect = pygame.Rect(obj_x, obj_y, 50, 50)

    if cont_rect.colliderect(obj_rect):
        if es_reciclable:
            puntos += 1
            if punto_sonido:
                punto_sonido.play()
        else:
            vidas -= 1
        obj_y = -50
        obj_x = random.randint(0, ANCHO - 50)
        es_reciclable = random.choice([True, False])

    
    pantalla.blit(fondo, (0, 0))

  
    pantalla.blit(contenedor_img, (contenedor_x, contenedor_y))
    if es_reciclable:
        pantalla.blit(reciclable_img, (obj_x, obj_y))
    else:
        pantalla.blit(contaminante_img, (obj_x, obj_y))

 
    texto = fuente.render(f"Puntos: {puntos}   |   Vidas: {vidas}", True, BLANCO)
    pantalla.blit(texto, (20, 20))

    if vidas <= 0:
        game_over = fuente_grande.render("💀 GAME OVER 💀", True, ROJO)
        pantalla.blit(game_over, (ANCHO//2 - 220, ALTO//2 - 50))
        pygame.display.flip()
        pygame.time.wait(2500)
        puntos = 0
        vidas = 3

    pygame.display.flip()
    clock.tick(60)
