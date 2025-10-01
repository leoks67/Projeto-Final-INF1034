import pygame
import os

width = 1920  #Largura Janela
height = 1080 #Altura Janela
tileset = None
mapa_plataforma = []
monstro = []
moeda_sprite = []
moeda = [[[700,500]],[[700,500],[800, 600],[900, 700]], [[700,500], [800,600], [900,700]]]
monstro_anim_frame = 1
monstro_anim_time = 0
moeda_anim_frame = 1
moeda_anim_time = 0
direcao = 0
pos_x = 200
pos_y = 890
vel = 0.25
no_ar = False
vel_y = 0
cooldown_pulo = 0
current_map = 1
pontos = '0'
MoedaColetada = [[False],[False,False,False], [False, False, False]]
colidindo = False
vida = 3
socando = False

def carregar_mapa(filename):
    global mapa_plataforma
    mapa_plataforma = []
    with open(filename, 'r') as f:
        for line in f:
            mapa_plataforma.append(line.strip())

def load():
    global fundo1, tileset, monstro_h, monstro_w, moeda, collider_mapa1, collider_mapa2, collider_mapa3, collider_mapa4, collider_mapa5, collider_mapa6, collider_mapa7, fundo2, sys_font, moeda_sprite, fundo3, coracao, gameover, clock
    sys_font =  pygame.font.Font(pygame.font.get_default_font(), 50)
    fundo1 = pygame.image.load("fundo1.png")
    fundo2 = pygame.image.load("fundo2.png")
    fundo3 = pygame.image.load("fundo3.png")
    tileset = pygame.image.load("tileset.png")
    for i in range(1, 37):
      monstro.append(pygame.image.load("monstro" + '%d' %i + ".png"))
    monstro_h = monstro[0].get_height()
    monstro_w = monstro[0].get_width()
    for i in range(1, 14):
      moeda_sprite.append(pygame.image.load("moeda" + '%d' %i + ".png"))
    collider_mapa1 = pygame.Rect(40, 920, 85, 73)
    collider_mapa2 = pygame.Rect(moeda[0][0][0], moeda[0][0][1], 100, 105)
    collider_mapa3 = pygame.Rect(458, 824, 198, 63)
    collider_mapa4 = pygame.Rect(660, 725, 198, 60)
    collider_mapa5 = pygame.Rect(1158, 825, 198, 60)
    collider_mapa6 = pygame.Rect(400, 962, 983, 35)
    collider_mapa7 = pygame.Rect(857, 625, 198, 63)
    coracao = pygame.image.load("coracao.png")
    gameover = pygame.image.load("gameover.png")
    clock = pygame.time.Clock()

def update(dt):
    global pos_x, pos_y, vel, monstro, monstro_anim_time, monstro_anim_frame, moeda_anim_time, moeda_anim_frame, direcao, no_ar, vel_y, cooldown_pulo, collider_jogador, current_map, pontos, MoedaColetada, collider_mapa2, colidindo, vida, socando
    old_x, old_y = pos_x, pos_y
    keys = pygame.key.get_pressed()
    if pos_x < 0:
        pos_x = 0
    #elif pos_x > width - monstro_w:
        #pos_x = width - monstro_w
    if pos_y < 0:
        pos_y = 0
    elif pos_y > height - monstro[0].get_height():
        pos_y = height - monstro[0].get_height()
    if pos_x > width:
        current_map += 1
        carregar_mapa(os.path.join(os.getcwd(), f'mapa{current_map}.txt'))
        pos_x = 0
    moeda_anim_time += dt
    if moeda_anim_time > 100:
        moeda_anim_frame = (moeda_anim_frame + 1) % len(moeda_sprite)
        moeda_anim_time = 0
    if keys[pygame.K_UP] and no_ar and cooldown_pulo <= 0 :
        vel_y = -4  # Define a velocidade inicial do pulo
        no_ar = True
        cooldown_pulo = 400
    if cooldown_pulo > 0:
        cooldown_pulo -= dt
        # Atualiza a posição vertical
    if no_ar:
        pos_y += vel_y * dt
            # Aplica a gravidade
        vel_y += 0.025 * dt
            # Verifica se o personagem está no chão
    if pos_y >= 890:
        pos_y = 890
        no_ar = False
        vel_y = 0
    if keys[pygame.K_RIGHT]:
       direcao = 0
       pos_x = pos_x + vel*dt
       if current_map == 3:
        if pos_x + monstro_w >= width:
            pos_x = width - monstro_w
       monstro_anim_time = monstro_anim_time + dt
       if monstro_anim_time > 100:
          monstro_anim_frame = monstro_anim_frame + 1
          if monstro_anim_frame > 3:
                monstro_anim_frame = 0
          monstro_anim_time = 0
    if keys[pygame.K_LEFT]:
       direcao = 6
       pos_x = pos_x - vel*dt
       monstro_anim_time = monstro_anim_time + dt
       if monstro_anim_time > 100:
          monstro_anim_frame = monstro_anim_frame + 1
          if monstro_anim_frame > 3:
                monstro_anim_frame = 0
          monstro_anim_time = 0
    if keys[pygame.K_f]:
       socando = True
       direcao = 28
       monstro_anim_time = monstro_anim_time + dt
       if monstro_anim_time > 100:
          monstro_anim_frame = monstro_anim_frame + 1
          if monstro_anim_frame > 3:
                monstro_anim_frame = 0
          monstro_anim_time = 0
    if keys[pygame.K_f] and keys[pygame.K_RIGHT]:
       socando = True
       direcao = 28
       monstro_anim_time = monstro_anim_time + dt
       if monstro_anim_time > 100:
          monstro_anim_frame = monstro_anim_frame + 1
          if monstro_anim_frame > 3:
                monstro_anim_frame = 0
          monstro_anim_time = 0
    if keys[pygame.K_f] and keys[pygame.K_LEFT]:
       socando = True
       direcao = 32
       monstro_anim_time = monstro_anim_time + dt
       if monstro_anim_time > 100:
          monstro_anim_frame = monstro_anim_frame + 1
          if monstro_anim_frame > 3:
                monstro_anim_frame = 0
          monstro_anim_time = 0
    if keys[pygame.K_RIGHT] and keys[pygame.K_UP]:
       direcao = 13
       pos_y = pos_y - vel*dt
       monstro_anim_time = monstro_anim_time + dt
       if monstro_anim_time > 100:
          monstro_anim_frame = monstro_anim_frame + 1
          if monstro_anim_frame > 3:
                monstro_anim_frame = 0
          monstro_anim_time = 0
    if keys[pygame.K_LEFT] and keys[pygame.K_UP]:
       direcao = 21
       pos_y = pos_y - vel*dt
       monstro_anim_time = monstro_anim_time + dt
       if monstro_anim_time > 100:
          monstro_anim_frame = monstro_anim_frame + 1
          if monstro_anim_frame > 3:
                monstro_anim_frame = 0
          monstro_anim_time = 0
    if keys[pygame.K_a] and 0 <= direcao < 6 or keys[pygame.K_a] and 13 <= direcao < 21:
       direcao = 29
       pos_x = pos_x + vel*dt
       monstro_anim_time = monstro_anim_time + dt
       if monstro_anim_time > 100:
          monstro_anim_frame = monstro_anim_frame + 1
          if monstro_anim_frame > 3:
                monstro_anim_frame = 0
          monstro_anim_time = 0
    if keys[pygame.K_a] and 6 <= direcao < 13 or keys[pygame.K_a] and 21 <= direcao < 29:
       direcao = 33
       pos_x = pos_x - vel*dt
       monstro_anim_time = monstro_anim_time + dt
       if monstro_anim_time > 100:
          monstro_anim_frame = monstro_anim_frame + 1
          if monstro_anim_frame > 3:
                monstro_anim_frame = 0
          monstro_anim_time = 0
    ajuste_x = 0.54
    ajuste_y = 0.9
    collider_jogador = pygame.Rect(pos_x+monstro_w*(1-ajuste_x)/2, pos_y+monstro_h*(1-ajuste_y)/2, monstro_w*ajuste_x, monstro_h*ajuste_y)
    if current_map == 1:
        for i, m in enumerate(moeda[0]):
            colliderMoeda = pygame.Rect(m[0], m[1], 100, 105)
            if collider_jogador.colliderect(colliderMoeda) and not MoedaColetada[0][i]:
                MoedaColetada[0][i] = True
                pontos = int(pontos) + 1
    elif current_map == 2:
        for i, m in enumerate(moeda[1]):
            colliderMoeda = pygame.Rect(m[0], m[1], 100, 105)
            if collider_jogador.colliderect(colliderMoeda) and not MoedaColetada[1][i]:
                MoedaColetada[1][i] = True
                pontos = int(pontos) + 1
    elif current_map == 3:
        for i, m in enumerate(moeda[2]):
            colliderMoeda = pygame.Rect(m[0], m[1], 100, 105)
            if collider_jogador.colliderect(colliderMoeda) and not MoedaColetada[2][i]:
                MoedaColetada[2][i] = True
                pontos = int(pontos) + 1
    #if collider_jogador.colliderect(collider_mapa1):
        #pos_x = old_x
        #pos_y = old_y
        #no_ar = False
        #vel_y = 0
        #vida += -1
    if collider_jogador.colliderect(collider_mapa3):
        pos_x = old_x
        pos_y = old_y
        no_ar = False
        vel_y = 0
    if collider_jogador.colliderect(collider_mapa4):
        pos_x = old_x
        pos_y = old_y
        no_ar = False
        vel_y = 0
    if collider_jogador.colliderect(collider_mapa5):
        pos_x = old_x
        pos_y = old_y
        no_ar = False
        vel_y = 0
    if collider_jogador.colliderect(collider_mapa6):
        pos_x = old_x
        pos_y = old_y
        no_ar = False
        vel_y = 0
        vida += -1
        pos_x = 200
        pos_y = 890
    if collider_jogador.colliderect(collider_mapa7):
        pos_x = old_x
        pos_y = old_y
        no_ar = False
        vel_y = 0
    else:
        no_ar = True

def draw_screen(screen):
    txt1 = sys_font.render("PONTOS: ", False, (255,255,255))
    txt2 = sys_font.render(str(pontos), False, (255,255,255))
    pontos_surface = sys_font.render("vidas: ", True, (255, 255, 255))
    screen.blit(pontos_surface, (100, 100))
    if current_map == 1:
        screen.blit(fundo1, (0, 0))
        screen.blit(txt1, txt1.get_rect(top =50, left=50))
        screen.blit(txt2, txt2.get_rect(top =50, left=300))
    elif current_map == 2:
        screen.blit(fundo2, (0, 0))
        screen.blit(txt1, txt1.get_rect(top =50, left=50))
        screen.blit(txt2, txt2.get_rect(top =50, left=300))
    elif current_map == 3:
        screen.blit(fundo3, (0, 0))
        screen.blit(txt1, txt1.get_rect(top =50, left=50))
        screen.blit(txt2, txt2.get_rect(top =50, left=300))
    for i, linha in enumerate(mapa_plataforma):
        for j, char in enumerate(linha):
            if char == "Y": #Plataforma grande
                screen.blit(tileset, (j*110, i*110), (30, 0, 350, 250))
            elif char == "L": #Plataforma pequena
                screen.blit(tileset, (j*100, i*100), (400, 0, 400, 200))
            elif char == "M": #Espinho
                screen.blit(tileset, (j*116, i*116), (520, 300, 280, 300))
            elif char == "T": #Triângulo
                screen.blit(tileset, (j*30, i*109), (0, 250, 30, 200))
    
    screen.blit(monstro[direcao+monstro_anim_frame], (pos_x, pos_y))
    if current_map == 1:
        pygame.draw.rect(screen, (0, 255, 0), (collider_mapa1.x, collider_mapa1.y , collider_mapa1.width, collider_mapa1.height), 2)
        for i, m in enumerate(moeda[0]):
            colliderMoeda = pygame.Rect(m[0], m[1], 100, 105)
            if not MoedaColetada[0][i]:
                pygame.draw.rect(screen, (0, 255, 0), (m[0], m[1], colliderMoeda.width, colliderMoeda.height), 2)
                screen.blit(moeda_sprite[moeda_anim_frame], (m[0], m[1]))
        pygame.draw.rect(screen, (0, 255, 0), (collider_mapa2.x, collider_mapa2.y , collider_mapa2.width, collider_mapa2.height), 2)
        pygame.draw.rect(screen, (0, 255, 0), (collider_mapa3.x, collider_mapa3.y , collider_mapa3.width, collider_mapa3.height), 2)
        pygame.draw.rect(screen, (0, 255, 0), (collider_mapa4.x, collider_mapa4.y , collider_mapa4.width, collider_mapa4.height), 2)
        pygame.draw.rect(screen, (0, 255, 0), (collider_mapa5.x, collider_mapa5.y , collider_mapa5.width, collider_mapa5.height), 2)
        pygame.draw.rect(screen, (0, 255, 0), (collider_mapa6.x, collider_mapa6.y , collider_mapa6.width, collider_mapa6.height), 2)
        pygame.draw.rect(screen, (0, 255, 0), (collider_jogador.x, collider_jogador.y, collider_jogador.width, collider_jogador.height), 2)
        pygame.draw.rect(screen, (0, 255, 0), (collider_mapa7.x, collider_mapa7.y , collider_mapa7.width, collider_mapa7.height), 2)
    elif current_map == 2:
        pygame.draw.rect(screen, (0, 255, 0), (collider_mapa1.x, collider_mapa1.y , collider_mapa1.width, collider_mapa1.height), 2)
        for i, m in enumerate(moeda[1]):
            colliderMoeda = pygame.Rect(m[0], m[1], 100, 105)
            if not MoedaColetada[1][i]:
                pygame.draw.rect(screen, (0, 255, 0), (m[0], m[1], colliderMoeda.width, colliderMoeda.height), 2)
                screen.blit(moeda_sprite[moeda_anim_frame], (m[0], m[1]))
        pygame.draw.rect(screen, (0, 255, 0), (collider_mapa3.x, collider_mapa3.y , collider_mapa3.width, collider_mapa3.height), 2)
        pygame.draw.rect(screen, (0, 255, 0), (collider_mapa4.x, collider_mapa4.y , collider_mapa4.width, collider_mapa4.height), 2)
        pygame.draw.rect(screen, (0, 255, 0), (collider_mapa5.x, collider_mapa5.y , collider_mapa5.width, collider_mapa5.height), 2)
        pygame.draw.rect(screen, (0, 255, 0), (collider_mapa6.x, collider_mapa6.y , collider_mapa6.width, collider_mapa6.height), 2)
        pygame.draw.rect(screen, (0, 255, 0), (collider_jogador.x, collider_jogador.y, collider_jogador.width, collider_jogador.height), 2)
        pygame.draw.rect(screen, (0, 255, 0), (collider_mapa7.x, collider_mapa7.y , collider_mapa7.width, collider_mapa7.height), 2)

    elif current_map == 3:
        pygame.draw.rect(screen, (0, 255, 0), (collider_mapa1.x, collider_mapa1.y , collider_mapa1.width, collider_mapa1.height), 2)
        for i, m in enumerate(moeda[2]):
            colliderMoeda = pygame.Rect(m[0], m[1], 100, 105)
            if not MoedaColetada[2][i]:
                pygame.draw.rect(screen, (0, 255, 0), (m[0], m[1], colliderMoeda.width, colliderMoeda.height), 2)
                screen.blit(moeda_sprite[moeda_anim_frame], (m[0], m[1]))
        pygame.draw.rect(screen, (0, 255, 0), (collider_mapa3.x, collider_mapa3.y , collider_mapa3.width, collider_mapa3.height), 2)
        pygame.draw.rect(screen, (0, 255, 0), (collider_mapa4.x, collider_mapa4.y , collider_mapa4.width, collider_mapa4.height), 2)
        pygame.draw.rect(screen, (0, 255, 0), (collider_mapa5.x, collider_mapa5.y , collider_mapa5.width, collider_mapa5.height), 2)
        pygame.draw.rect(screen, (0, 255, 0), (collider_mapa6.x, collider_mapa6.y , collider_mapa6.width, collider_mapa6.height), 2)
        pygame.draw.rect(screen, (0, 255, 0), (collider_jogador.x, collider_jogador.y, collider_jogador.width, collider_jogador.height), 2)
        pygame.draw.rect(screen, (0, 255, 0), (collider_mapa7.x, collider_mapa7.y , collider_mapa7.width, collider_mapa7.height), 2)
    if vida == 3:
        screen.blit(coracao,(30,100))
        screen.blit(coracao,(200,100))
        screen.blit(coracao,(370,100))
    elif vida == 2:
        screen.blit(coracao,(30,100))
        screen.blit(coracao,(200,100))
    elif vida == 1:
        screen.blit(coracao,(30,100))
    elif vida == 0:
        screen.blit(gameover, (0, 0))
        
   
def draw_menu(screen):
    font = pygame.font.Font(None, 74)
    text_continue = font.render('Continuar (C)', True, (255, 255, 255))
    text_restart = font.render('Reiniciar (R)', True, (255, 255, 255))
    text_quit = font.render('Fechar (Q)', True, (255, 255, 255))
    continue_rect = text_continue.get_rect(center=(width // 2, height // 2 - 150))
    pygame.draw.rect(screen, (0, 0, 0, 128), continue_rect.inflate(20, 20))
    screen.blit(text_continue, continue_rect)
    restart_rect = text_restart.get_rect(center=(width // 2, height // 2))
    pygame.draw.rect(screen, (0, 0, 0, 128), restart_rect.inflate(20, 20))
    screen.blit(text_restart, restart_rect)
    quit_rect = text_quit.get_rect(center=(width // 2, height // 2 + 150))
    pygame.draw.rect(screen, (0, 0, 0, 128), quit_rect.inflate(20, 20))
    screen.blit(text_quit, quit_rect)

    pygame.display.update()

def reset_game():
    global pos_x, pos_y, vel, no_ar, vel_y, cooldown_pulo, direcao, monstro_anim_frame, monstro_anim_time, moeda_anim_frame, moeda_anim_time, current_map, pontos, MoedaColetada, vida
    pos_x = 200
    pos_y = 890
    vel = 0.25
    no_ar = False
    vel_y = 0
    cooldown_pulo = 0
    direcao = 0
    monstro_anim_frame = 1
    monstro_anim_time = 0
    moeda_anim_frame = 1
    moeda_anim_time = 0
    current_map = 1
    pontos = 0
    vida = 3
    screen.blit(fundo1, (0, 0))
    MoedaColetada = [[False],[False,False,False], [False, False, False]]
    carregar_mapa(os.path.join(os.getcwd(), 'mapa1.txt'))

def main_loop(screen):
    global clock
    running = True
    in_menu = False
    while running:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False
                break
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_ESCAPE:
                    in_menu = not in_menu
            if(vida == 0):
                        if e.key == pygame.K_r:
                            reset_game()

        if in_menu:
            draw_menu(screen)
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    running = False
                    break
                if e.type == pygame.KEYDOWN:
                    if e.key == pygame.K_ESCAPE:
                        in_menu = False
                    if e.key == pygame.K_c:
                        in_menu = False
                    
                    if e.key == pygame.K_r:
                            reset_game()    
                    
                    in_menu = False
                    if e.key == pygame.K_q:
                        running = False

        else:
            clock.tick(60)
            dt = clock.get_time()
            update(dt)
            draw_screen(screen)
            pygame.display.update()

# Programa principal
pygame.init()
screen = pygame.display.set_mode((width, height))

# Carrega o mapa do arquivo
carregar_mapa(os.path.join(os.getcwd(), 'mapa1.txt'))
load()
reset_game()
main_loop(screen)
pygame.quit()