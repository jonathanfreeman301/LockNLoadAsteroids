import pygame as p
import random

p.init()
clock = p.time.Clock()
p.display.set_caption("Asteroids")
width = 1920
height  = 1080
screen = p.display.set_mode((width, height))
p.mixer.music.load('assets/betalobbymenubwalk.wav')
p.mixer.music.play(-1)
lostlife = p.mixer.Sound('assets/hitball.wav')
hitasteroid = p.mixer.Sound('assets/hitHurt.wav')
collected = p.mixer.Sound('assets/scored.wav')

black = (0, 0, 0)
white = (255, 255, 255)
gray = (125, 125, 125)
green = (0, 255, 0)
red = (255, 0, 0)
blue = (0, 128, 255)

player = p.Rect(width/2, height/2, 45, 20)
damage = 50
lives = 5
player_speed_y = 0
player_speed_x = 0
bullets = []
asteroids = []
asteroidbullets = []
asteroidsplit = []
gameover = False
powerup_spawn = 5000
last_powerup = p.time.get_ticks()
powerups = []
numpowerups = 0
maxpowerups = 3
powerupstoremove = []
powerup_colors = {"health": green, "bigbullet": blue, "gun": red}
shotgun_mode = False
shotgun_timer = 0
big_bullet = 0
win = False
start = True
game = False

def spawnPowerUp():
    poweruptype = random.choice(["health", "bigbullet", "gun"])
    xpos = random.randint(0, width)
    ypos = random.randint(0, height)
    powerups.append({
        "type": poweruptype,
        "rect": p.Rect(xpos, ypos, 30, 30),
        "color": powerup_colors[poweruptype]
    })
def draw_gameover():
    font_big = p.font.Font(None, 200)
    font_small = p.font.Font(None, 60)
    text1 = font_big.render("GAME OVER", True, red)
    text2 = font_small.render("Press R to Restart or ESC to Quit", True, white)
    rect1 = text1.get_rect(center=(width/2, height/2 - 100))
    rect2 = text2.get_rect(center=(width/2, height/2 + 50))
    screen.blit(text1, rect1)
    screen.blit(text2, rect2)


lives_font = p.font.Font(None, 25)
lives_text = lives_font.render(f"Lives: {lives}", True, white)
lives_text_rect = lives_text.get_rect(center=(80, 80))

def draw_win():
    win_font = p.font.Font(None, 120)
    win_text = win_font.render("And so it left, locks fully loaded...", True, white)
    win_text_rect = win_text.get_rect(center = (960, 140))

    thanks_font = p.font.Font(None, 60)
    thanks_text = thanks_font.render("I hope you enjoyed playing (or watching) Glock N Load.", True, white)
    thanks_text_rect = thanks_text.get_rect(center = (960, 900))

    keybryan_scaled = p.transform.scale(keybryan, (440, 208))

    screen.blit(keybryan_scaled, (740, 436))
    screen.blit(win_text, win_text_rect)
    screen.blit(thanks_text, thanks_text_rect)
    return

def draw_start():
    title_font = p.font.Font(None, 120)
    title_text = title_font.render("Glock N Load (Lock N Load(Asteroids))", True, white)
    title_text_rect = title_text.get_rect(center=(960, 440))

    instruct_font = p.font.Font(None, 60)
    instruct_text = instruct_font.render("Press SPACE to play or ESCAPE to quit", True, gray)
    instruct_text_rect = instruct_text.get_rect(center=(960, 540))

    screen.blit(title_text, title_text_rect)
    screen.blit(instruct_text, instruct_text_rect)

    keybryan_scaled = p.transform.scale(keybryan, (165, 78))
    locklet_scaled = p.transform.scale(locklet, (96, 132))
    redlocklet_scaled = p.transform.scale(redlocklet, (96, 132))
    pinklocklet_scaled = p.transform.scale(pinklocklet, (96, 132))
    greenlocklet_scaled = p.transform.scale(greenlocklet, (96, 132))
    orangelocklet_scaled = p.transform.scale(orangelocklet, (96, 132))
    yeolelocklet_scaled = p.transform.scale(yeolelocklet, (96, 132))
    screen.blit(keybryan_scaled, (877, 300))
    screen.blit(locklet_scaled, (241, 586))
    screen.blit(redlocklet_scaled, (490, 721))
    screen.blit(pinklocklet_scaled, (739, 856))
    screen.blit(greenlocklet_scaled, (1013, 856))
    screen.blit(orangelocklet_scaled, (1262, 721))
    screen.blit(yeolelocklet_scaled, (1511, 586))


def getHealth(type):
    if type == "Yellow":
        return 10
    if type == "Red":
        return 20
    if type == "Pink":
        return 5
    if type == "Green":
        return 10
    if type == "Ole":
        return 30

def getHitbox(type, xpos, ypos):
    if type == "Yellow":
        return p.Rect(xpos, ypos, 60, 107)
    if type == "Red":
        return p.Rect(xpos, ypos, 120, 214)
    if type == "Pink":
        return p.Rect(xpos, ypos, 90, 160)
    if type == "Green":
        return p.Rect(xpos, ypos, 90, 160)
    if type == "Ole":
        return p.Rect(xpos, ypos, 240, 420)

NumAsteroids = 10
AsteroidTypes = ["Yellow", "Red", "Pink", "Green", "Ole"]
keybryan = p.image.load("assets/KeyBryan.png")
keybryanshoot = p.image.load("assets/KeyBryanShoott.png")
locklet = p.image.load("assets/locklet.png")
redlocklet = p.image.load("assets/redlocklet.png")
pinklocklet = p.image.load("assets/pinklocklet.png")
greenlocklet = p.image.load("assets/greenlocklet.png")
yeolelocklet = p.image.load("assets/yeolelocklet.png")
orangelocklet = p.image.load("assets/orangelocklet.png")
AsteroidSpeeds = [-3, -2, -1, 1, 2, 3]

def regrow(a):
    for i in range(3):
        if AsteroidTypes[i] == a["type"]:
            new_type =  AsteroidTypes[i + 1]
            xpos = a["xpos"]
            ypos = a["ypos"]
            new_asteroid = {
                "xpos": xpos,
                "ypos": ypos,
                "xvel": a["xvel"],
                "yvel": a["yvel"],
                "type": new_type,
                "health": getHealth(new_type),
                "hitbox": getHitbox(new_type, xpos, ypos)
            }
            asteroids.append(new_asteroid)
            asteroids.remove(a)

def split(a):
    if a in asteroids:
        asteroids.remove(a)
        asteroidsplit.remove(a)
    if a["type"] == "Yellow":
        return
    else:
        for i in range(4):
            if AsteroidTypes[i] == a["type"]:
                new_type = AsteroidTypes[i - 1]
                xpos = a["xpos"]
                ypos = a["ypos"]
                asteroids.append({
                    "xpos": xpos + 50,
                    "ypos": ypos + 50,
                    "xvel": random.choice(AsteroidSpeeds),
                    "yvel": random.choice(AsteroidSpeeds),
                    "type": new_type,
                    "health": getHealth(new_type),
                    "hitbox": getHitbox(new_type, xpos + 50, ypos + 50)
                })
                asteroids.append({
                    "xpos": xpos - 50,
                    "ypos": ypos - 50,
                    "xvel": random.choice(AsteroidSpeeds),
                    "yvel": random.choice(AsteroidSpeeds),
                    "type": new_type,
                    "health": getHealth(new_type),
                    "hitbox": getHitbox(new_type, xpos - 50, ypos - 50)
                })

playing = True
while playing:
    now = p.time.get_ticks()
    for event in p.event.get():
        if event.type == p.QUIT or p.key.get_pressed()[p.K_ESCAPE]:
            playing = False
        if event.type == p.KEYDOWN:
            if event.key == p.K_r:
                lives = 5
                player.x, player.y = width/2, height/2
                bullets.clear()
                asteroidbullets.clear()
                asteroids.clear()
                powerups.clear()
                big_bullet = 0
                numpowerups = 0
                gameover = False
                for i in range(NumAsteroids):
                    type = random.choice(AsteroidTypes)
                    xpos = random.randint(0, width)
                    ypos = random.randint(0, height)
                    asteroids.append({
                        "xpos": xpos,
                        "ypos": ypos,
                        "xvel": random.choice(AsteroidSpeeds),
                        "yvel": random.choice(AsteroidSpeeds),
                        "type": type,
                        "health": getHealth(type),
                        "hitbox": getHitbox(type, xpos, ypos)
                    })
                    
            if event.key == p.K_w:
                player_speed_y = -1
            if event.key == p.K_s:
                player_speed_y = 1
            if event.key == p.K_a:
                player_speed_x = -1
            if event.key == p.K_d:
                player_speed_x = 1
        if event.type == p.KEYUP:
            if event.key in (p.K_w, p.K_s):
                player_speed_y = 0
            if event.key in (p.K_a, p.K_d):
                player_speed_x = 0
        if event.type == p.MOUSEBUTTONDOWN:
            mx, my = p.mouse.get_pos()
            direction = p.Vector2(mx - player.x, my - player.y).normalize()
            if shotgun_mode:
                angles = [15, 0, -15]
                for angle in angles:
                    rotated_shot = direction.rotate(angle)
                    bullets.append({
                        "pos": p.Vector2(player.x, player.y),
                        "vel": rotated_shot * 2
                    })
            else:
                bullets.append({
                    "pos": p.Vector2(player.x, player.y),
                    "vel": direction * 2
                })
                screen.blit(keybryanshoot, (player.x, player.y))

    if now - last_powerup >= powerup_spawn and numpowerups < maxpowerups:
        spawnPowerUp()
        numpowerups += 1
        last_powerup = now

    for pu in powerups:
        if pu["rect"].colliderect(player):
            if pu["type"] == "health":
                lives += 2
            if pu["type"] == "bigbullet":
                big_bullet += 10
            if pu["type"] == "gun":
                shotgun_mode = True
                shotgun_timer = p.time.get_ticks()
            powerups.remove(pu)
            collected.play()
            numpowerups -= 1
    
    if shotgun_mode and p.time.get_ticks() - shotgun_timer > 2000:
        shotgun_mode = False

    for pu in powerupstoremove:
        powerupstoremove.remove(pu)

    for a in asteroids:
        #Yellow Locklet
        if a["type"] == "Yellow":
            a["xpos"] += a["xvel"] * 0.5
            a["ypos"] += a["yvel"] * 0.5

        #Red Locklet
        elif a["type"] == "Red":
            direction = p.Vector2((player.x - a["xpos"]), (player.y - a["ypos"])).normalize()
            a["xpos"] += direction.x
            a["ypos"] += direction.y

        #Green locklet
        elif a["type"] == "Green":
            if random.randint(0, 1000) == 10:
                direction = p.Vector2(player.x - a["xpos"], player.y - a["ypos"]).normalize()
                asteroidbullets.append({
                    "pos": p.Vector2(a["xpos"], a["ypos"]),
                    "vel": direction * 0.1
                })
            a["xpos"] += a["xvel"] * 0.5
            a["ypos"] += a["yvel"] * 0.5

        #Pink Locklet
        elif a["type"] == "Pink":
            if random.randint(0, 1000) == 10:
                for target in asteroids:
                    if target is a:
                        continue
                    dx = target["xpos"] - a["xpos"]
                    dy = target["ypos"] - a["ypos"]
                    distance = (dx**2 + dy**2) ** 0.5
                    if distance < 100:
                        regrow(target)
            a["xpos"] += a["xvel"] * 0.5
            a["ypos"] += a["yvel"] * 0.5

        #Ye Ole Locklet
        elif a["type"] == "Ole":
            if random.randint(0, 1000) == 10:
                type = random.choice(AsteroidTypes)
                xpos = a["xpos"] + random.randint(-30, 30)
                ypos = a["ypos"] + random.randint(-30, 30)
                asteroids.append({
                    "xpos": xpos,
                    "ypos": ypos,
                    "xvel": random.choice(AsteroidSpeeds),
                    "yvel": random.choice(AsteroidSpeeds),
                    "type": type,
                    "health": getHealth(type),
                    "hitbox": getHitbox(type, xpos, ypos)
                })
            a["xpos"] += a["xvel"] * 0.5
            a["ypos"] += a["yvel"] * 0.5

        if a["type"] != "Ole":
            if random.randint(0, 3000) == 10:
                regrow(a)

        if a["health"] <= 0:
            asteroidsplit.append(a)
            break

        #Locklet Screen Wrapping
        if a["xpos"] > width: a["xpos"] = 0
        if a["xpos"] < 0: a["xpos"] = width
        if a["ypos"] > height: a["ypos"] = 0
        if a["ypos"] < 0: a["ypos"] = height 
        a["hitbox"].topleft = (a["xpos"], a["ypos"])
        if a["hitbox"].colliderect(player):
            lives -= 1
            lostlife.play()
            asteroids.remove(a)

    for a in asteroidsplit:
        split(a)

    #Green locklet Shoot
    for b in asteroidbullets:
        b["pos"] += b["vel"]
        astbullet_rect = p.Rect(int(b["pos"].x), int(b["pos"].y), 20, 20) 
        if astbullet_rect.colliderect(player):
            asteroidbullets.remove(b)
            lives -= 1
            lostlife.play()

    for b in bullets:
        b["pos"] += b["vel"]
        bullet_rect = p.Rect(int(b["pos"].x), int(b["pos"].y), 20 + big_bullet, 20 + big_bullet)

        for a in asteroids: 
            if bullet_rect.colliderect(a["hitbox"]):
                a["health"] -= damage
                bullets.remove(b)
                hitasteroid.play()
                break

    player.y += player_speed_y
    player.x += player_speed_x

    if lives <= 0:
        gameover = True

    if gameover:
        screen.fill(black)
        asteroids.clear()
        asteroidbullets.clear()
        bullets.clear()
        draw_gameover()
        p.display.flip()
        continue

    if start:
        screen.fill(black)
        asteroids.clear()
        bullets.clear()
        asteroidbullets.clear()
        draw_start()
        p.display.flip()
        for event in p.event.get():
            if event.type == p.KEYDOWN:
                if event.key == p.K_ESCAPE:
                    p.quit()
                if event.key == p.K_SPACE:
                    start = False
                    for i in range(NumAsteroids):
                        type = random.choice(AsteroidTypes)
                        xpos = random.randint(0, width)
                        ypos = random.randint(0, height)
                        asteroids.append({
                            "xpos": xpos,
                            "ypos": ypos,
                            "xvel": random.choice(AsteroidSpeeds),
                            "yvel": random.choice(AsteroidSpeeds),
                            "type": type,
                            "health": getHealth(type),
                            "hitbox": getHitbox(type, xpos, ypos)
                        })
        continue
    
    if len(asteroids) == 0 and not win:
        win = True
        bullets.clear()
        asteroidbullets.clear()
        
    if win: 
        screen.fill(black)
        draw_win()
        p.display.flip()
        for event in p.event.get():
            if event.type == p.KEYDOWN:
                if event.key == p.K_ESCAPE:
                    p.quit()
                if event.key == p.K_r:
                        lives = 5
                        player.x, player.y = width/2, height/2
                        bullets.clear()
                        asteroidbullets.clear()
                        asteroids.clear()
                        powerups.clear()
                        big_bullet = 0
                        numpowerups = 0
                        player_speed_x = 0
                        player_speed_y = 0
                        win = False
                        for i in range(NumAsteroids):
                            type = random.choice(AsteroidTypes)
                            xpos = random.randint(0, width)
                            ypos = random.randint(0, height)
                            asteroids.append({
                                "xpos": xpos,
                                "ypos": ypos,
                                "xvel": random.choice(AsteroidSpeeds),
                                "yvel": random.choice(AsteroidSpeeds),
                                "type": type,
                                "health": getHealth(type),
                                "hitbox": getHitbox(type, xpos, ypos)
                            })
                    # win = False
                    # for i in range(NumAsteroids):
                    #     type = random.choice(AsteroidTypes)
                    #     xpos = random.randint(0, width)
                    #     ypos = random.randint(0, height)
                    #     asteroids.append({
                    #         "xpos": xpos,
                    #         "ypos": ypos,
                    #         "xvel": random.choice(AsteroidSpeeds),
                    #         "yvel": random.choice(AsteroidSpeeds),
                    #         "type": type,
                    #         "health": getHealth(type),
                    #         "hitbox": getHitbox(type, xpos, ypos)
        continue

    #Player Screen Wrapping
    if player.x > width: player.x = 0
    if player.x < 0: player.x = width
    if player.y > height: player.y = 0
    if player.y < 0: player.y = height
    
    #Drawing things
    screen.fill(black)
    lives_font = p.font.Font(None, 25)
    lives_text = lives_font.render(f"Lives: {lives}", True, white)
    lives_text_rect = lives_text.get_rect(center=(80, 80))

    if player.x < p.mouse.get_pos()[0]:
        player_img = keybryan
    elif player.x > p.mouse.get_pos()[0]:
        player_img = p.transform.flip(keybryan, True, False)

    screen.blit(lives_text, lives_text_rect) #Draw lives
    screen.blit(player_img, (player.x, player.y)) #Draw Player

    for pu in powerups:
        p.draw.rect(screen, pu["color"], pu["rect"])

    for b in bullets:
        # p.draw.rect(screen, white, (int(b["pos"].x + 10), int(b["pos"].y)), 4)
        p.draw.rect(screen, white, (int(b["pos"].x + 10), int(b["pos"].y), 20 + big_bullet, 20 + big_bullet))
    for b in asteroidbullets:
        p.draw.circle(screen, gray, (int(b["pos"].x + 10), int(b["pos"].y)), 4)

    yellowscaled = p.transform.scale(locklet, (60, 107))
    redscaled = p.transform.scale(redlocklet, (120, 214))
    greenscaled = p.transform.scale(greenlocklet, (90, 160))
    pinkscaled = p.transform.scale(pinklocklet, (90, 160))
    olescaled = p.transform.scale(yeolelocklet, (240, 420))
    for a in asteroids:
        if a["type"] == "Yellow":
            screen.blit(yellowscaled, (int(a["xpos"]), int(a["ypos"])))
        elif a["type"] == "Red":
            screen.blit(redscaled, (int(a["xpos"]), int(a["ypos"])))
        elif a["type"] == "Pink":
            screen.blit(pinkscaled, (int(a["xpos"]), int(a["ypos"])))
        elif a["type"] == "Green":
            screen.blit(greenscaled, (int(a["xpos"]), int(a["ypos"])))
        elif a["type"] == "Ole":
            screen.blit(olescaled, (int(a["xpos"]), int(a["ypos"])))
    p.display.flip()
    clock.tick(240)
