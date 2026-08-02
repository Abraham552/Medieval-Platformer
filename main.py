#2d platformer game. Follows a kni 
                if event.key==pygame.K_SPACE or event.key==pygame.K_UP or event.key==pygame.K_w:
                    player.jump()
                if event.key==pygame.K_ESCAPE:
                    running=False


        keys=pygame.key.get_pressed()
        player.vel_x=0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player.vel_x= -player.speed
            player.facing_right=False
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player.vel_x=player.speed
            player.facing_right=True


        player.update(platforms)

        player_rect=player.get_rect()
        for coin in coins:
            if not coin.collected and player_rect.colliderect(coin.get_rect()):
                coin.collected=True
                player.gold +=10


        screen.fill(SKY_BLUE)


        for platform in platforms:
            platform.draw(screen)

        for coin in coins:
            coin.draw(screen)


        player.draw(screen)
        draw_hud(screen,player)
        font=pygame.font.Sysfont(None,22)
        controls=font.render("WASD and Arrow keys to move, space for jump, and escape to quit. Good luck!",True,DARK_GREY)
        screen.blit(controls,(SCREEN_WIDTH // 2-controls.get_width() // 2,SCREEN_HEIGHT-25))
        pygame.display.flip()
        clock.tick(FPS)


    pygame.quit()
    sys.exit()


if __name__ =="__main__":
    main()






