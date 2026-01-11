def load_sprite(path, size=None, colorkey=(255,255,255)):
    try:
        img = pygame.image.load(path)
        if img.get_alpha() is None:
            img = img.convert()
            img.set_colorkey(colorkey)
        else:
            img = img.convert_alpha()
        if size:
            img = pygame.transform.scale(img, size)
        return img
    except Exception as e:
        print(f"Erreur de chargement de l'image {path}: {e}")
        surf = pygame.Surface(size if size else (32,32))
        surf.fill((255,0,255))
        return surf

import pygame
import os

# Classe Ennemi simple
class SimpleEnemy:
    def __init__(self, x, y, sprite):
        self.x = x
        self.y = y
        self.width = 32
        self.height = 32
        self.sprite = sprite
        self.direction = 1
        self.speed = 2
        self.is_dead = False

    def update(self, blocks):
        if self.is_dead:
            return
        self.x += self.speed * self.direction
        enemy_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        for block in blocks:
            if enemy_rect.colliderect(block):
                self.direction *= -1
                self.x += self.speed * self.direction * 2
        if self.x < 0 or self.x + self.width > 800:
            self.direction *= -1

    def draw(self, screen):
        if not self.is_dead:
            screen.blit(self.sprite, (self.x, self.y))

# Classe Pièce
class Coin:
    def __init__(self, x, y, sprite):
        self.x = x
        self.y = y
        self.radius = 12
        self.collected = False
        self.sprite = sprite

    def draw(self, screen):
        if not self.collected:
            screen.blit(self.sprite, (self.x - self.radius, self.y - self.radius))

# Classe Mario
class Mario:
    def __init__(self, x, y, sprite):
        self.x = x
        self.y = y
        self.width = 32
        self.height = 48
        self.sprite = sprite
        self.vel_x = 0
        self.vel_y = 0
        self.on_ground = False
        self.lives = 3
        self.is_dead = False

    def handle_input(self, keys):
        self.vel_x = 0
        if keys[pygame.K_LEFT]:
            self.vel_x = -3  # moins rapide en l'air aussi
        if keys[pygame.K_RIGHT]:
            self.vel_x = 3
        # Saut plus naturel : moins puissant, plus progressif
        if keys[pygame.K_SPACE]:
            if self.on_ground and not hasattr(self, 'jumping'):
                self.vel_y = -17  # saut un peu plus puissant
                self.on_ground = False
                self.jumping = True
        else:
            if hasattr(self, 'jumping'):
                if self.vel_y < -4:
                    self.vel_y = -4  # Permet un saut plus court si on relâche vite
                del self.jumping

    def update(self, blocks):
        if self.is_dead:
            return
        self.vel_y += 0.8  # gravité un peu plus forte
        if self.vel_y > 10:
            self.vel_y = 10
        self.x += self.vel_x
        self.y += self.vel_y
        self.on_ground = False
        mario_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        for block in blocks:
            if mario_rect.colliderect(block):
                if self.vel_y > 0:
                    espace = 0                    
                    self.y = block.top - self.height - espace
                    self.vel_y = 0
                    self.on_ground = True
        # Ajout : considérer le sol virtuel comme "on_ground"
        # On récupère la hauteur de sol depuis la variable globale mario_y si elle existe
        try:
            sol_y = globals()["mario_y"]
        except KeyError:
            sol_y = 580
        if abs(self.y - sol_y) < 2:
            self.on_ground = True
        if self.y > 750:
            self.lives -= 1
            self.respawn()

    def respawn(self):
        self.x = 100
        self.y = 500
        self.vel_x = 0
        self.vel_y = 0
        self.is_dead = False
        if self.lives <= 0:
            self.is_dead = True

    def draw(self, screen):
        if not self.is_dead:
            screen.blit(self.sprite, (self.x, self.y))

def main():
    # ...existing code...
    pygame.init()
    screen = pygame.display.set_mode((1200, 800))
    pygame.display.set_caption("Mario Game")
    clock = pygame.time.Clock()

    # Chargement des images
    img_dir = os.path.join(os.path.dirname(__file__), "img")
    bg_img = load_sprite(os.path.join(img_dir, "background.jpeg"), (1200, 800), colorkey=None)
    mario_img = load_sprite(os.path.join(img_dir, "mario.gif"), (64, 96))
    # obs_img removed (opstacle.png deleted)
    obs1_img = load_sprite(os.path.join(img_dir, "opstacle1.png"), (75, 75))
    obs2_img = load_sprite(os.path.join(img_dir, "opstacle2.png"), (75, 75))
    obs3_img = load_sprite(os.path.join(img_dir, "opstacle3.png"), (75, 75))
    coin_img = load_sprite(os.path.join(img_dir, "coin.png"), (32, 32))
    # Placement des pièces (coins)
    coins = [
        Coin(600, 540, coin_img),
        Coin(950, 540, coin_img),
        Coin(500, 440, coin_img),
        Coin(800, 440, coin_img),
        Coin(170, 350, coin_img),
        Coin(470, 250, coin_img),
        Coin(900, 250, coin_img)
    ]
    score = 0
    # ...existing code...

    # Ajout de 3 obstacles au même niveau que Mario
    mario_y = 580 # Mario flotte à cette hauteur
    mario = Mario(10, mario_y, mario_img)  # Remet Mario à gauche au niveau des obstacles
    obstacles = [
        pygame.Rect(200, 575, 75, 75),
        pygame.Rect(550, 575, 75, 75),
        pygame.Rect(900, 575, 75, 75)
    ]
    # Deux obstacles2.png proches dans le ciel après chaque obstacle au sol
    sky_obstacles = []
    sky_y = 470
    sky_gap = 0  # aucun espace entre les deux
    for obs in obstacles:
        x1 = obs.x + 100
        # Premier opstacle2.png
        sky_obstacles.append(('obs2', pygame.Rect(x1, sky_y, 75, 75)))
        # opstacle3.png au centre
        x3 = x1 + 75
        sky_obstacles.append(('obs3', pygame.Rect(x3, sky_y, 75, 75)))
        # Deuxième opstacle2.png à droite
        x2 = x3 + 75
        sky_obstacles.append(('obs2', pygame.Rect(x2, sky_y, 75, 75)))

    # Ajout des nouveaux obstacles dans le ciel (hors boucle principale)
    first_obs2 = sky_obstacles[0][1]
    # Premier extra obstacle2
    extra_obs2_rect = pygame.Rect(first_obs2.x - 160, first_obs2.y - 90, 75, 75)
    sky_obstacles.append(('obs2', extra_obs2_rect))
    # Ajouter un obstacle3 à gauche de ce nouvel obstacle2
    extra_obs3_rect = pygame.Rect(extra_obs2_rect.x - 75, extra_obs2_rect.y, 75, 75)
    sky_obstacles.append(('obs3', extra_obs3_rect))

    # Calculer la différence de hauteur entre le premier obs2 et le extra_obs2
    hauteur_diff = first_obs2.y - extra_obs2_rect.y
    # Ajouter un nouvel obstacle2 au-dessus et à droite du précédent
    new_obs2_x = extra_obs2_rect.x + 150
    new_obs2_y = extra_obs2_rect.y - hauteur_diff
    new_obs2_rect = pygame.Rect(new_obs2_x, new_obs2_y, 75, 75)
    sky_obstacles.append(('obs2', new_obs2_rect))

    # Ajouter un autre obstacle2 au même niveau que le précédent, plus à droite
    same_level_obs2_x = new_obs2_rect.x + 150
    same_level_obs2_y = new_obs2_rect.y
    same_level_obs2_rect = pygame.Rect(same_level_obs2_x, same_level_obs2_y, 75, 75)
    sky_obstacles.append(('obs2', same_level_obs2_rect))
    # Ajouter un obstacle3 juste à côté (à droite)
    same_level_obs3_x = same_level_obs2_rect.x + 75
    same_level_obs3_y = same_level_obs2_rect.y
    same_level_obs3_rect = pygame.Rect(same_level_obs3_x, same_level_obs3_y, 75, 75)
    sky_obstacles.append(('obs3', same_level_obs3_rect))
    # Ajouter un obstacle2 juste à droite de ce obstacle3
    same_level_obs2b_x = same_level_obs3_rect.x + 75
    same_level_obs2b_y = same_level_obs3_rect.y
    same_level_obs2b_rect = pygame.Rect(same_level_obs2b_x, same_level_obs2b_y, 75, 75)
    sky_obstacles.append(('obs2', same_level_obs2b_rect))
    # Ajouter un autre obstacle2 au même niveau, encore plus à droite
    same_level_obs2c_x = same_level_obs2b_rect.x + 150
    same_level_obs2c_y = same_level_obs2b_rect.y
    same_level_obs2c_rect = pygame.Rect(same_level_obs2c_x, same_level_obs2c_y, 75, 75)
    sky_obstacles.append(('obs2', same_level_obs2c_rect))
    # Ajouter un obstacle3 juste à droite de ce dernier obstacle2
    same_level_obs3b_x = same_level_obs2c_rect.x + 75
    same_level_obs3b_y = same_level_obs2c_rect.y
    same_level_obs3b_rect = pygame.Rect(same_level_obs3b_x, same_level_obs3b_y, 75, 75)
    sky_obstacles.append(('obs3', same_level_obs3b_rect))
    # Ajouter un obstacle2 juste à droite de ce dernier obstacle3
    same_level_obs2d_x = same_level_obs3b_rect.x + 75
    same_level_obs2d_y = same_level_obs3b_rect.y
    same_level_obs2d_rect = pygame.Rect(same_level_obs2d_x, same_level_obs2d_y, 75, 75)
    sky_obstacles.append(('obs2', same_level_obs2d_rect))
    # Ajouter un autre obstacle2 juste à droite du dernier obstacle2 ajouté
    same_level_obs2e_x = same_level_obs2d_rect.x + 150
    same_level_obs2e_y = same_level_obs2d_rect.y
    same_level_obs2e_rect = pygame.Rect(same_level_obs2e_x, same_level_obs2e_y, 75, 75)
    sky_obstacles.append(('obs2', same_level_obs2e_rect))
    # Ajouter un autre obstacle3 juste à droite de ce dernier obstacle2
    same_level_obs3c_x = same_level_obs2e_rect.x + 75
    same_level_obs3c_y = same_level_obs2e_rect.y
    same_level_obs3c_rect = pygame.Rect(same_level_obs3c_x, same_level_obs3c_y, 75, 75)
    sky_obstacles.append(('obs3', same_level_obs3c_rect))
    # Ajouter un obstacle3 juste à droite de ce dernier obstacle2
    same_level_obs3b_x = same_level_obs2c_rect.x + 75
    same_level_obs3b_y = same_level_obs2c_rect.y
    same_level_obs3b_rect = pygame.Rect(same_level_obs3b_x, same_level_obs3b_y, 75, 75)
    sky_obstacles.append(('obs3', same_level_obs3b_rect))
    # Ajouter un obstacle2 juste à droite de ce dernier obstacle3
    same_level_obs2d_x = same_level_obs3b_rect.x + 75
    same_level_obs2d_y = same_level_obs3b_rect.y
    same_level_obs2d_rect = pygame.Rect(same_level_obs2d_x, same_level_obs2d_y, 75, 75)
    sky_obstacles.append(('obs2', same_level_obs2d_rect))

    # ...existing code...

    # ...existing code...
    mario.vel_y = 0
    gravity = 0.8
    jump_power = -13
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        # Mouvement horizontal avec collision latérale stricte
        move_speed = 2
        old_x = mario.x
        if keys[pygame.K_LEFT]:
            mario.x -= move_speed
        if keys[pygame.K_RIGHT]:
            mario.x += move_speed
        # Collision latérale stricte avec obstacles (empêche de passer à côté)
        mario_rect = pygame.Rect(mario.x, mario.y, mario.width, mario.height)
        for obs in obstacles:
            if mario_rect.colliderect(obs):
                # Si Mario n'est pas au-dessus de l'obstacle (donc pas en saut)
                if not (mario.y + mario.height <= obs.y + 5):
                    # Bloquer le déplacement horizontal si Mario est au sol (il doit sauter pour passer)
                    if mario.on_ground:
                        mario.x = old_x
                    if keys[pygame.K_SPACE] and mario.on_ground:
                        # Autoriser le saut par-dessus l'obstacle
                        pass

        # Gestion du saut et de la physique

        mario.handle_input(keys)
        mario.update(obstacles)
        # Gestion de la collecte des pièces
        mario_rect = pygame.Rect(mario.x, mario.y, mario.width, mario.height)
        for coin in coins:
            if not coin.collected:
                coin_rect = pygame.Rect(coin.x - coin.radius, coin.y - coin.radius, coin.radius*2, coin.radius*2)
                if mario_rect.colliderect(coin_rect):
                    coin.collected = True
                    score += 1

        # Permettre à Mario d'atterrir sur l'obstacle2 du ciel
        mario_rect = pygame.Rect(mario.x, mario.y, mario.width, mario.height)
        for sky_obs in sky_obstacles:
            if isinstance(sky_obs, tuple):
                kind, rect = sky_obs
                if kind == 'obs2':
                    # Collision verticale descendante stricte : Mario doit atterrir pile sur l'obstacle
                    if mario_rect.colliderect(rect):
                        if mario.vel_y > 0 and (mario.y + mario.height) - rect.top < 20:
                            mario.y = rect.top - mario.height
                            mario.vel_y = 0
                            mario.on_ground = True
                            # Correction : recalcule le rect pour éviter la vibration
                            mario_rect = pygame.Rect(mario.x, mario.y, mario.width, mario.height)
        # Empêcher Mario de sortir de l'écran
        if mario.x < 0:
            mario.x = 0
        if mario.x > 1200 - mario.width:
            mario.x = 1200 - mario.width

        # Empêcher Mario de tomber sous le sol de base
        if mario.y > mario_y:
            mario.y = mario_y
            mario.vel_y = 0

        screen.blit(bg_img, (0, 0))
        for obs in obstacles:
            screen.blit(obs1_img, (obs.x, obs.y))
        for sky_obs in sky_obstacles:
            if isinstance(sky_obs, tuple):
                kind, rect = sky_obs
                if kind == 'obs2':
                    screen.blit(obs2_img, (rect.x, rect.y))
                elif kind == 'obs3':
                    screen.blit(obs3_img, (rect.x, rect.y))
            else:
                screen.blit(obs2_img, (sky_obs.x, sky_obs.y))
        # Dessiner les pièces
        for coin in coins:
            coin.draw(screen)
        # Dessiner Mario avec un espace visuel s'il est sur opstacle2.png ou opstacle1.png
        espace_visuel = 0
        # Pour opstacle2.png (dans le ciel)
        for sky_obs in sky_obstacles:
            if isinstance(sky_obs, tuple):
                kind, rect = sky_obs
                if kind == 'obs2':
                    if abs((mario.y + mario.height) - rect.top) < 2:
                        espace_visuel = 20
        # Pour opstacle1.png (au sol)
        for obs in obstacles:
            if abs((mario.y + mario.height) - obs.top) < 2:
                espace_visuel = 20
        screen.blit(mario.sprite, (mario.x, mario.y - espace_visuel))
        # Afficher le score
        font = pygame.font.SysFont(None, 48)
        score_text = font.render(f"Score: {score}", True, (255, 215, 0))
        screen.blit(score_text, (20, 20))
        pygame.display.flip()
        clock.tick(60)

        # Terminer le jeu si toutes les pièces sont collectées
        if all(coin.collected for coin in coins):
            # Afficher GAME OVER
            font = pygame.font.SysFont(None, 96)
            text = font.render("GAME OVER", True, (255, 0, 0))
            rect = text.get_rect(center=(600, 400))
            screen.fill((0, 0, 0))
            screen.blit(text, rect)
            pygame.display.flip()
            pygame.time.wait(2000)  # Pause 2 secondes
            running = False

    pygame.quit()

if __name__ == "__main__":
    main()
