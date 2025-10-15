import pygame
import time
import random



def registrarse():
    print("")
    print("")
    print("")
    print("")
    print("")
    user_name = ""
    user_mail = ""
    user_password = ""
    illegal_password = False
    start_language = "English"
    real_user_name = "User_0001"
    language = input("Choose a language: ")
    if language == "español":
        language = "Español"
    if language == "english":
        language = "English"
    if language == "":
        language = start_language
    elif language == "Español":
        user_name = input("Ingrese su nombre de usuario: ")
        user_mail = input("Ingrese su dirección de correo electrónico: ")
        user_password = input("Ingrese su contraseña: ")
        if user_name == "":
            user_name = real_user_name
        if user_mail == "":
            user_mail = "No_registered"
        if user_password == "":
            illegal_password = True

        while illegal_password:
            user_password = input("No se puede utilizar esa contraseña.  Por favor, ingrese una nueva. ")
            if user_password != "":
                illegal_password = False

        if not illegal_password:
            print("")
            print("")
            print("¡Registro exitoso!")
            print("")
            print("Nombre de usuario: ", user_name)
            print("Correo electónico: ", user_mail)
            print("Contraseña: ", "*" * len(user_password))
            hol = input('"Enter" para empezar a jugar')
        if illegal_password:
            print("No se pudo registrar correctamente. Por favor, regístrese de nuevo e ingrese una contraseña.")






    elif language == "English":
        user_name = input("Enter your user name: ")
        user_mail = input("Enter your e-mail address: ")
        user_password = input("Enter your password: ")
        if user_name == "":
            user_name = real_user_name
        if user_mail == "":
            user_mail = "No_registered"
        if user_password == "":
            illegal_password = True

        while illegal_password:
            user_password = input("This password cannot be used.  Please, enter a new one. ")
            if user_password != "":
                illegal_password = False

        if not illegal_password:
            print("")
            print("")
            print("¡Registry successful!")
            print("")
            print("User name: ", user_name)
            print("e-mail address: ", user_mail)
            print("Password: ", "*" * len(user_password))
            hol = input('"Intro" for start plaing ')
        if illegal_password:
            print("Registration failed. Please register again and enter a password.")
registrarse()


def mayor(a,b):
    ret = 0
    if a < b:
        ret = b
    if b < a:
        ret = a
    return ret



def niveles(a):
    a

def rand(a,b):
    ret = 0
    b_2 = 1
    while b_2 <= b:
        ret += random.random
    if ret < a:
        ret = a
    return ret

print("")
print("")
print("")
print("")
print("")

# 1. Inicializar Pygame
pygame.init()

# 2. Configurar la pantalla
fuente = pygame.font.Font(None, 36)
ancho_pantalla = 800
alto_pantalla = 600
pantalla = pygame.display.set_mode((ancho_pantalla, alto_pantalla))
pygame.display.set_caption("Mi primer juego con Pygame")

# 3. Cargar el sprite
# Asegúrate de que 'heroe.png' esté en la misma carpeta que tu script.
try:
    proyectil_imagen = pygame.image.load("proyectil.png")
    enemy_imagen = pygame.image.load("enemy2.png")
    npc_imagen = pygame.image.load("npc3.png")
    heroe_imagen = pygame.image.load("pp2.png")
    fondo_del_mapa = pygame.image.load("fondo n.png")
except pygame.error as e:
    print(f"Error al cargar la imagen: {e}")
    pygame.quit()
    exit()

# 4. Obtener el rectángulo de la imagen para posicionarla
heroe_rect = heroe_imagen.get_rect()
heroe_rect.center = (ancho_pantalla // 2, alto_pantalla // 2)

enemy_rect = enemy_imagen.get_rect()
enemy_rect.center = (ancho_pantalla // 4, alto_pantalla // 2)

npc_rect = npc_imagen.get_rect()
npc_rect.center = (ancho_pantalla // 2 + ancho_pantalla // 4, alto_pantalla // 2)

proyectil_rect = proyectil_imagen.get_rect()
proyectil_rect.center = (enemy_rect.x + 45, enemy_rect.y + 16)

#definir velocidad del personaje
velocidad = 3
velocidad_enemigo = 1
entero_velocidad_enemigo = int(velocidad_enemigo)
nivel = entero_velocidad_enemigo
proyectil = False
cooldown_del_proyectil = nivel
es_posible_disparar = False
cooldown_del_proyectil_2 = 0
velocidad_del_proyectil = nivel * 2
otra_variable_para_el_proyectil_que_sirve_para_que_el_mismo_no_se_salga_del_mapa_____XD____ = False

# 5. Bucle principal del juego
corriendo = True
Sonido_Principal_del_juego = pygame.mixer.Sound("2° Game Song.wav")
Sonido_Principal_del_juego.play()
hola = True
hola_2 = True
c = True






while corriendo:
    if nivel == 4 and hola:
        hola = False
    if nivel == 8 and hola_2:
        hola_2 = False

    niveles(nivel)
    #Acá está todo lo que tenga que ver con los cálculos de la posición, velocidad, y no sé qué más del proyectil
    cooldown_del_proyectil_2 += 1 / nivel
    velocidad_del_proyectil = nivel * 2
    cooldown_del_proyectil = nivel
    if cooldown_del_proyectil_2 == cooldown_del_proyectil:
        cooldown_del_proyectil_2 = 0
        cooldown_del_proyectil = nivel
        proyectil = True
    if proyectil:
        es_posible_disparar = True
    if es_posible_disparar and heroe_rect.x > enemy_rect.x:
        cooldown_del_proyectil_2 += nivel / 5
    proyectil_rect.x += velocidad_del_proyectil
    if proyectil_rect.x > ancho_pantalla or proyectil_rect.x + 15 < 0:
        otra_variable_para_el_proyectil_que_sirve_para_que_el_mismo_no_se_salga_del_mapa_____XD____ = True
    if proyectil_rect.y > alto_pantalla or proyectil_rect.y + 5 < 0:
        otra_variable_para_el_proyectil_que_sirve_para_que_el_mismo_no_se_salga_del_mapa_____XD____ = True

    if proyectil_rect.x + 15 >= heroe_rect.x + 2 and proyectil_rect.y + 5 >= heroe_rect.y + 2:
        if proyectil_rect.x <= heroe_rect.x + 30 and proyectil_rect.y <= heroe_rect.y + 30:
            corriendo = False
    cooldown_del_proyectil_2 += nivel / 5
    if otra_variable_para_el_proyectil_que_sirve_para_que_el_mismo_no_se_salga_del_mapa_____XD____:
        proyectil = False
        es_posible_disparar = False
    

    #Esta nota es simplemente para separar
    entero_velocidad_enemigo = int(velocidad_enemigo)

    #Si el nivel es diez... ¡¡¡¡¡¡Ganaste!!!!!!
    if nivel == 10:
        corriendo = False
    nivel = entero_velocidad_enemigo

    # Manejar eventos (cerrar la ventana)
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False
    teclas = pygame.key.get_pressed()

    #movimiento del personaje principal
    if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
        heroe_rect.x -= velocidad
        velocidad_enemigo += 0.0009
    if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
        heroe_rect.x += velocidad
        velocidad_enemigo += 0.0009
    if teclas[pygame.K_UP] or teclas[pygame.K_w]:
        heroe_rect.y -= velocidad
        velocidad_enemigo += 0.0009
    if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
        heroe_rect.y += velocidad
        velocidad_enemigo += 0.0009

    #Si el jugador toca al enemigo, pierde
    if enemy_rect == heroe_rect:
        corriendo = False
    nivel = entero_velocidad_enemigo
    
    #movimiento del enemigo
    if heroe_rect.x < enemy_rect.x:
        time.sleep(0.02)
        enemy_rect.x += entero_velocidad_enemigo
        velocidad_enemigo += 0.0009
    if heroe_rect.x > enemy_rect.x:
        time.sleep(0.02)
        enemy_rect.x -= entero_velocidad_enemigo
        velocidad_enemigo += 0.0009
    if heroe_rect.y < enemy_rect.y:
        time.sleep(0.02)
        enemy_rect.y += entero_velocidad_enemigo
        velocidad_enemigo += 0.0009
    if heroe_rect.y > enemy_rect.y:
        time.sleep(0.02)
        enemy_rect.y -= entero_velocidad_enemigo
        velocidad_enemigo += 0.0009

    #límites del mapa
    if heroe_rect.x + 32 > ancho_pantalla:
        heroe_rect.x = ancho_pantalla - 32
    if heroe_rect.x <= 0:
        heroe_rect.x = 0
    if heroe_rect.y + 32 > alto_pantalla:
        heroe_rect.y = alto_pantalla - 32
    if heroe_rect.y <= 0:
        heroe_rect.y = 0

    if entero_velocidad_enemigo == velocidad:
        velocidad += 1
    # 6. Dibujar en la pantalla
        #17/9. Dibujar el relleno de la pantalla con la imagen del pasto
    ancho_fondo, alto_fondo = fondo_del_mapa.get_size()
    for x in range(0, ancho_pantalla, ancho_fondo):
        for y in range(0, alto_pantalla, alto_fondo):
            pantalla.blit(fondo_del_mapa, (x, y))

    # Dibujar el sprite en su posición
    pantalla.blit(proyectil_imagen, proyectil_rect)
    pantalla.blit(heroe_imagen, heroe_rect)
    pantalla.blit(enemy_imagen, enemy_rect)
    pantalla.blit(npc_imagen, npc_rect)

    # 7. Actualizar la pantalla
    pygame.display.flip()




# 8. Salir de Pygame
if nivel == 10:
    time.sleep(2)
pygame.quit()
print("Game Over")
print("Nivel", nivel)
if nivel == 10:
    print("¡¡¡Ganaste!!!")