import os
import sys
import pygame as pg
import random
import time


WIDTH, HEIGHT = 1100, 650

DELTA={
    pg.K_UP:(0,-5),
    pg.K_DOWN:(0,+5),
    pg.K_LEFT:(-5,0),
    pg.K_RIGHT:(+5,0),
}

os.chdir(os.path.dirname(os.path.abspath(__file__)))

def check_bound(rct: pg.Rect) -> tuple[bool, bool]:
    yoko , tate = True , True
    if rct.left < 0 or WIDTH < rct.right:
        yoko = False
    if rct.top < 0 or HEIGHT < rct.bottom:
        tate = False
    return yoko , tate 

def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.png")    
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200

    bb_img= pg.Surface((20, 20))
    pg.draw.circle(bb_img, (255, 0, 0), (10, 10), 10)
    bb_img.set_colorkey((0, 0, 0))
    bb_rct = bb_img.get_rect()  
    bb_rct.centerx = random.randint(0, WIDTH)  
    bb_rct.centery = random.randint(0, HEIGHT)  
    vx, vy = +5, +5 

    clock = pg.time.Clock()
    tmr = 0 

    def gameover(screen: pg.Surface) -> None:
        gameover_img=pg.Surface((WIDTH,HEIGHT))
        pg.draw.rect(gameover_img,(0,0,0),pg.Rect(0,0,WIDTH,HEIGHT))
        gameover_img.set_alpha(128)
        screen.blit(gameover_img,[0,0])
    
        fonto= pg.font.Font(None, 100)
        txt = fonto.render("Game Over",True,(255,255,255))
        txt_rct = txt.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(txt,txt_rct)
    
        a_img = pg.image.load("fig/8.png")
        a_img = pg.transform.rotozoom(a_img,0,1.5)
        a_img_copy = a_img.copy()
        a_img_copy = pg.transform.flip(a_img_copy, True, False)
        a_rct = a_img.get_rect(center=(WIDTH // 2, HEIGHT // 2 ))
        screen.blit(a_img,[a_rct[0]+230,a_rct[1]])
        screen.blit(a_img_copy,[a_rct[0]-230,a_rct[1]])
    
        pg.display.update()
        time.sleep(5)

    def init_bb_imgs() -> tuple[list[pg.Surface],list[int]]:
        bb_imgs = []
        for r in range(1, 11):
            bb_img= pg.Surface((20*r, 20*r))
            pg.draw.circle(bb_img, (255, 0, 0), (10*r, 10*r), 10*r)
            bb_img.set_colorkey((0, 0, 0))
            bb_imgs.append(bb_img)
        
        bb_accs= [a for a in range(1, 11)]
        return bb_imgs,bb_accs

    def get_kk_imgs() -> dict[tuple[int,int],pg.Surface]:
        kk_img_flip = pg.transform.flip(kk_img, True, False)

        kk_dict = {
            (0, 0): pg.transform.rotozoom(kk_img, 0, 1.0),         
            (-5, 0): pg.transform.rotozoom(kk_img, 0, 1.0),         
            (-5, -5): pg.transform.rotozoom(kk_img, -45, 1.0),     
            (-5, +5): pg.transform.rotozoom(kk_img, +45, 1.0),      
            (0, -5): pg.transform.rotozoom(kk_img, -90, 1.0),      
            (0, +5): pg.transform.rotozoom(kk_img, +90, 1.0),       
            (+5, 0): pg.transform.rotozoom(kk_img_flip, 0, 1.0),    
            (+5, -5): pg.transform.rotozoom(kk_img_flip, +45, 1.0), 
            (+5, +5): pg.transform.rotozoom(kk_img_flip, -45, 1.0), 
        }
        return kk_dict
    
    bb_imgs, bb_accs = init_bb_imgs()
    kk_imgs = get_kk_imgs()

    while True:
        idx = min(tmr // 500, 9)
        for event in pg.event.get():
            if event.type == pg.QUIT: 
                return

        if kk_rct.colliderect(bb_rct): 
            gameover(screen)
            return

        screen.blit(bg_img, [0, 0]) 

        key_lst = pg.key.get_pressed()
        sum_mv = [0, 0]

        for key , mv in DELTA.items():
            if key_lst[key]:
                sum_mv[0] += mv[0] #横
                sum_mv[1] += mv[1]  #縦
                            
        kk_rct.move_ip(sum_mv)
        kk_img= kk_imgs[tuple(sum_mv)]

        if check_bound(kk_rct) != (True, True):
            # 横か縦のどちらかがはみ出ていたら
            kk_rct.move_ip(-sum_mv[0], -sum_mv[1])  # 更新前の位置に戻す

        screen.blit(kk_img, kk_rct)

        avx = vx * bb_accs[idx]
        avy = vy * bb_accs[idx]
        bb_rct.move_ip(avx, avy)
        bb_img = bb_imgs[idx]
        center = bb_rct.center
        bb_rct.width = bb_img.get_width()
        bb_rct.height = bb_img.get_height()
        bb_rct.center = center

        yoko, tate = check_bound(bb_rct)
        if not yoko:  # 横方向にはみ出ていたら
            vx *= -1  # vxの符号を反転させる
        if not tate:  # 縦方向にはみ出ていたら
            vy *= -1  # vyの符号を反転させる

        screen.blit(bb_img, bb_rct)

        pg.display.update()
        tmr += 1
        clock.tick(50)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
