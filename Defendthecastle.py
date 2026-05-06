try:
    # -*- coding: cp1252 -*-
    import random
    import pygame
    import time
    import thread
    import os
    from base64 import *
    
    pygame.init()
    
    pantalla = pygame.display.set_mode( ( 1000, 600 ) )
    contG = 0
    rmouse = pygame.Rect( 0, 0, 10, 10 )
    
    def creacioarxiusmonstres():
        os.listdir( "log/monstres" )
        
        open1 = open( "log/nivells/monstres" )
        lista1m = open1.readlines()
        open1.close()
        lista2m = []
        lista3m = []
        
        for i in lista1m:
            lista2m.append( i.split( "," ) )
        
        for i in lista2m:
            for j in i:
                try:
                    int( j )
                except:
                    lista3m.append( j )
            
        
        
        listadir = os.listdir("log/monstres")
        
        for i in lista3m:
            if listadir.count( i ) == 0:
                w = open( "log/monstres/"+i, "w" )
                w.write( "0" )
                w.close()
    creacioarxiusmonstres()
    
    
    # # # # # # #  # # # # # ##  # # # # # ##  #
    class Parida():
        def __init__( self ):
            lista111 = open( "log/x" ).readlines()
            lista222 = []
            
            for i in lista111:
                lista222.append( decodestring( i ) )
            
            writer = open( "log/x", "w" )
            
            writer.writelines( lista222 )
            
            writer.close()
            
            
            self.listainsultos = ["subnormal", "jilipoyas", "hijo puta", "cabron", "retrasado", "imbecil", "hijo de puta", "capullo"]
            self.respuestas1 = open( "log/x" ).readlines()
            self.respuestas = []
            for i in self.respuestas1:
                self.respuestas.append( i.replace( "\n", "" ) )
            
            
            
            lista111 = open( "log/x" ).readlines()
            lista222 = []
            
            for i in lista111:
                lista222.append( encodestring( i ) )
            
            writer = open( "log/x", "w" )
            writer.write( "" )
            writer.writelines( lista222 )
            
            writer.close()
    
     # # # # #  # # # # ##   ##  # # # ##  # # # # # # 
        
    
    
    parida1 = Parida()
    
    #imatges
    castleimage = pygame.image.load( "images/castle1.png" )
    castleimage2 = pygame.image.load( "images/castle2.png" )
    
    #variables varies...
    
    
    #colors
    rojo = ( 255, 0, 0 )
    verde = ( 0, 255, 0 )
    verdeo = ( 0, 100, 0 )
    azul = ( 0, 0, 255 )
    negro = ( 0, 0, 0 )
    blanco = ( 255, 255, 255 )
    
    rojoo = ( 150, 0, 0 )
    
    def createimg( archivo ):
        return pygame.image.load( "images/" + archivo + ".png" )
    
    #CLASSES
    
    class Sonido():
        def __init__( self, archivo ):
            self.sound = pygame.mixer.Sound( "sounds/" + str( archivo ) + ".wav" )
            volreader = open( 'log/conf' )
            vol_i = volreader.readline()        
            volreader.close()        
            self.volumenfloat = float( vol_i )
            
        def reproducir( self, loops = 0, maxtime = 0, fade_ms = 0 ):
            if self.sound.get_volume() > self.volumenfloat:
                self.sound.set_volume( self.volumenfloat )
                
            self.sound.play( loops, maxtime, fade_ms )
            
        def volumen( self ):
            for i in listasons:
                i.sound.set_volume( self.volumenfloat )
    
        
        def detener( self ):
            self.sound.stop()
            
    #sons
    click = Sonido( "click" )
    click3 = Sonido( "click3" )
    error = Sonido( "error" )
    amb1 = Sonido( "ambient/ambiente1" )
    amb2 = Sonido( "ambient/ambiente2" )
    llamp1 = Sonido( "ambient/llamp1" )
    llamp2 = Sonido( "ambient/llamp2" )
    lluvia = Sonido( "ambient/lluvia" )
    explosio2 = Sonido( "canon/disparo2" )
    carga = Sonido( "canon/carga" )
    bateg = Sonido( "bateg" )
    run1 = Sonido( "enemics/run1" )
    BSO1 = Sonido( "BSO1" )
    sell = Sonido( "sell" )
    listasons = [ click, error, amb1, amb2, llamp1, llamp2, lluvia, explosio2, carga, bateg, run1, BSO1, sell ]
    
    
    class Dades():
        def __init__( self ):
            
            dadesreader = open( 'log/dades' )
            dades_i = dadesreader.readlines()        
            dadesreader.close()
            self.puntos = int( dades_i[ 1 ] )
            self.dinero = int( dades_i[ 2 ] )
            self.nivel = int(dades_i[ 3 ] )
            self.vidas = int( dades_i[ 0 ] ) + self.nivel / 10
    
            self.exp = int(dades_i[ 4 ] )
            self.guardar_o_no = 'no'
            self.vidas2 = int( dades_i[ 0 ] )
            self.puntos2 = self.puntos
            self.dinero2 = self.dinero
            self.nivel2 = self.nivel
            self.exp2 = self.exp
            self.cont = 0
            self.cont2 = 0
            self.image_lb = pygame.image.load( "images/llistabalas.png" )
            self.barrabalas = 60
            self.lvlup = 100 + 50 * self.nivel
            self.ronda = 1
            self.contGG = 0
            self.contGG2 = 0
            self.fondo = 1
            self.tick = 20
            self.record = 0
            self.disparos = 0
            self.impactes = 0
            
            rrr = open( "log/dif" )
            self.dificultad = rrr.readline()
            rrr.close()
            
            #opciones antilag
            atr = open( 'log/antilag' )
            atr_l = atr.readline().split('/')
            atr.close()
            
            if atr_l[ 0 ] == "0":
                atr_l[ 0 ] = False
            if atr_l[ 1 ] == "0":
                atr_l[ 1 ] = False
            if atr_l[ 2 ] == "0":
                atr_l[ 2 ] = False        
                
            self.altf = atr_l[ 0 ]
            self.rotb = atr_l[ 1 ]
            self.remm = atr_l[ 2 ]
            
            
            self.fuente1 = pygame.font.SysFont( "Verdana", 20, True, False )
            self.fuente2 = pygame.font.SysFont( "Verdana", 72, True, False )
            self.fuente = pygame.font.Font("fonts/j.ttf", 20)
            self.fuente22 = pygame.font.Font("fonts/j.ttf", 30)
            self.fuentenum = pygame.font.Font("fonts/num.ttf", 25)
            self.fuentenum2 = pygame.font.Font("fonts/num.ttf", 16)
            self.fuente69 = pygame.font.Font("fonts/num.ttf", 40)
            self.fuenteCR = pygame.font.SysFont( "Arial", 10, True, False )
            
            self.textV = self.fuente2.render( "Ronda superada!", 0, verdeo )
            self.textL = self.fuente2.render( "Ronda fallida...", 0, rojo )
            
            
        def datareload( self ):
            self.cont = 0
            self.cont2 = 0
        
        def utilitzardades( self, contG ):
            if self.vidas < 0:
                self.vidas = 0        
            self.textvidas = self.fuente1.render( "Vidas:" + str( self.vidas ), 0, rojo )
            self.textpuntos = self.fuente1.render( "Puntos:" + str( self.puntos ), 0, azul )
            self.textdinero = self.fuente1.render( "Dinero:" + str( self.dinero ), 0, verdeo )
            self.textexp = self.fuente1.render( "Nivel: " + str( self.nivel )+' ('+str(self.exp)+'/'+str(self.lvlup)+')', 0, ( 255, 100, 0 ) )
            self.textronda = self.fuente1.render( "RONDA:" + str( self.ronda ), 0, ( 155, 0, 255 ) )
            pantalla.blit( self.textexp, ( 245, 0 ) )
            pantalla.blit( self.textvidas, ( 900, 0 ) )
            pantalla.blit( self.textpuntos, ( 730, 0 ) )
            pantalla.blit( self.textdinero, ( 540, 0 ) )
            pantalla.blit( self.textronda, ( 10, 100 ) )
            
            if self.exp >= self.lvlup:
                self.nivel += 1
                self.exp = 0
                
            self.lvlup = 100 + 50 * self.nivel
            
            if self.vidas < 0:
                self.vidas = 0
            
            if contG % 25 == 0:
                self.puntos += 1 + self.nivel / 4
        
        def guardarpartida( self ):
            for j in creadormonstres1.listaenemigos:
                if j.vida > 0:
                    self.guardar_o_no = 'no'
                    if j.sprite.rect.left < 0 and self.vidas > 0:
                        self.guardar_o_no = 'si'
            for j in creadormonstres1.listaenemigos:
                if j.vida > 0 and j.sprite.rect.left > 0:
                    self.guardar_o_no = 'no'
                                                         
        
            if self.guardar_o_no == 'si':
                if self.vidas > 0:
                    self.cont += 1
                    if self.cont == 70:
                        print 'partida guardada'
                        writer = open( 'log/dades', 'w' )
                        writer.write( str( str( self.vidas2 ) + '\n' + str( self.puntos2 ) + '\n' + str( self.dinero ) + '\n' + str( self.nivel ) + '\n' + str( self.exp ) ) )
                        writer.close()
                        
                        
                        abrir2 = open( "log/records" )
                        list69 = abrir2.readlines()
                        abrir2.close()
                        if dades1.ronda > int( list69[ 0 ] ):
                            abrir2 = open( "log/records", "w" )
                            abrir2.write( str( dades1.ronda )+ "\n" + str(int(list69[ 1 ])) + "\n" + str(int(list69[2])) + "\n" + list69[ 3 ] )
                            abrir2.close()
                        for i in creadormonstres1.listaenemigos:
                            abrir = open( "log/monstres/"+i.nombre )
                            var69 = int( abrir.readline() )
                            if i.vida <= 0:
                                var69 += 1
                                self.record += 1
                            abrir.close()
                            abrir = open( "log/monstres/"+i.nombre, "w" )
                            abrir.write( str( var69 ) )
                            abrir.close()
                            abrir = open( "log/records" )
                            var96 = abrir.readlines()
                            abrir.close()
                            if self.record > int( var96[ 1 ] ):
                                abrir = open( "log/records", "w" )
                                abrir.write( str(int(var96[ 0 ])) +"\n"+ str( self.record ) +"\n"+ str(int(var96[ 2 ]))+"\n"+var96[ 3 ] )
                                abrir.close()
                        abrir = open( "log/records" )
                        listxx = abrir.readlines()
                        abrir.close()
                        abrir = open( "log/records", "w" )
                        abrir.write( listxx[ 0 ] + listxx[ 1 ] + str( int( listxx[ 2 ] ) + dades1.disparos) + "\n" + str( int(listxx[ 3 ]) + dades1.impactes ) )
                        abrir.close()
                                
                            
                            
                    pantalla.blit( self.textV, ( 160, 200 ) )
                    if self.cont > 80:
                        return True
                    else:
                        return False
                    
                else:
                    run1.reproducir( -1 )
                
            self.guardar_o_no = 'si'
            
            if self.vidas <= 0:
                self.cont2 += 1
                pantalla.blit( self.textL, ( 240, 200 ) )
                if self.cont2 > 80:
                    return 'derrota'
                
            
        def listabalas( self ):
            if self.puntos >= 2 and self.puntos < 4:
                self.barrabalas = 12
            if self.puntos >= 4 and self.puntos < 8:
                self.barrabalas = 32
            if self.puntos >= 8 and self.puntos < 12:
                self.barrabalas = 60
            if self.puntos >= 12 and self.puntos < 14:
                self.barrabalas = 109
            if self.puntos >= 14 and self.puntos < 20:
                self.barrabalas = 132
            if self.puntos >= 20 and self.puntos < 30:
                self.barrabalas = 155
            if self.puntos >= 30:
                self.barrabalas = 190
                
            pygame.draw.line( pantalla, ( 0, 180, 0 ), ( 15, 5 ), ( 20 + self.barrabalas, 5 ), 8 )
            pantalla.blit( self.image_lb, ( 20, 2 ) )
            pygame.draw.rect( pantalla, negro, pygame.Rect( 15, 2, 205, 70 ), 2 )
        
        def cambiarfons( self ):
            
            if self.contGG == 4540:
                lluvia.reproducir( -1 )
                
            #print self.contGG
            self.contGG += 1
            if self.contGG > self.contGG2 + 500:
                self.contGG2 = self.contGG
    
                if self.fondo <= 8:
                    self.fondo += 1
                    
             
    
                
            if self.fondo == 9:
                
                if self.contGG % 1465 == 0:
                    pantalla.blit( createimg( "llamp" ), ( 0, 0 ) )
                if self.contGG % 1469 == 0:
                    pantalla.blit( createimg( "llamp" ), ( 0, 0 ) )            
                if self.contGG % 1470 == 0:
                    pantalla.blit( createimg( "llamp" ), ( 0, 0 ) )            
                
                if self.contGG % 1500 == 0:
                    llamp1.reproducir()
                    
                if self.contGG % 1965 == 0:
                    pantalla.blit( createimg( "llamp" ), ( 0, 0 ) )
                if self.contGG % 1969 == 0:
                    pantalla.blit( createimg( "llamp" ), ( 0, 0 ) )            
                if self.contGG % 1970 == 0:
                    pantalla.blit( createimg( "llamp" ), ( 0, 0 ) )
                    
                if self.contGG % 2000 == 0:
                    llamp2.reproducir()
     
            return createimg( "fondo1" + str( self.fondo ) )
            
    
    dades1 = Dades()
        
    class Bala():
        def __init__( self, img, costepuntos, costedinero, dano, velocidad, ondaexp, hielo, veneno, num, coord ):
            self.img = pygame.image.load( "images/" + img + ".png" )    
            self.costepuntos = costepuntos
            self.costedinero = costedinero
            self.dano = dano
            self.velocidad = velocidad
            self.ondaexp = ondaexp
            self.hielo = hielo
            self.veneno = veneno
            self.num = num
            self.nombre = img
            
            self.coord = coord
            self.spriteb = pygame.sprite.Sprite()
            self.spriteb.image = createimg( "u_buy" )
            self.spriteb.rect = createimg( "u_buy" ).get_rect()
            #self.spriteb.rect.left = 65
            #self.spriteb.rect.top = 328         
            
    
            self.sprite = pygame.sprite.Sprite()
            self.sprite.image = self.img
            self.sprite.rect = self.img.get_rect()
            self.sprite.rect.left = 65
            self.sprite.rect.top = 328        
            
            
            
    b = open( "log/balas" )
    w = b.readline().split( "/" )
    balabasura = Bala( "balabasura", 1, 0, 50, 15, 1, 'no', 'no', w[ 0 ], ( 70, 70 ) )
    balanegra = Bala( "balanegra", 4, 20, 100, 10, 1, 'no', 'no', w[ 1 ], ( 70, 220 ) )
    balanegra_g = Bala( "balanegra_g", 8, 100, 150, 5, 1, 'no', 'no', w[ 2 ], ( 70, 370 ) )
    balafuego = Bala( "balafuego", 12, 350, 200, 15, 1, 'no', 'no', w[ 3 ], ( 70, 520 ) )
    balahielo = Bala( "balahielo", 12, 350, 100, 12, 1, 'si', 'no', w[ 4 ], ( 470, 70 ) )
    balaveneno = Bala( "balaveneno", 14, 400, 100, 15, 1, 'no', 'si', w[ 5 ], ( 470, 220 ) )
    balalila = Bala( "balalila", 20, 650, 300, 20, 1, 'no', 'no', w[ 6 ], ( 470, 370 ) )
    balamortal = Bala( "balamortal", 30, 1000, 1000, 10, 100, 'no', 'no', w[ 7 ], ( 470, 520 ) )
    listabalas = [ balabasura, balanegra, balanegra_g, balafuego, balahielo, balaveneno, balalila, balamortal ]
    b.close()
    
    
    class Canyon():
        def __init__( self, inclinee, bala ):
            self.inclinee = inclinee
            self.bala = bala
            self.click1 = 0
            self.click2 = 0
            self.calcul = 0
            self.contador1 = 0
            self.inclinee2 = 0
            self.barra = pygame.Rect( 30, 270, 1, 10 )
                  
                   
        def click( self, contG ):
            if dades1.puntos > canyon1.bala.costepuntos:
                if self.click1 == 0:
                    self.click1 = contG
                else:
                    self.click2 = contG
                    if self.calcul == 0:
                        self.calcul = self.click2 - self.click1
                    if self.calcul > 20:
                        self.calcul = 20
                
            
            
            
        def disparar( self, contG, dades1 ):
            if self.calcul != 0:
                if self.contador1 == 0:
                    explosio2.reproducir()
                    self.bala.sprite.rect.top = 328-self.inclinee/2 - 5
                    self.inclinee2 = self.inclinee
                    
                
                self.contador1 += 1
                pantalla.blit( self.bala.sprite.image, self.bala.sprite.rect )
                self.bala.sprite.rect.left += self.bala.velocidad
                self.bala.sprite.rect.top += 20 - self.calcul + self.contador1/2 - self.inclinee2/3
                
                if self.bala.sprite.rect.top > 550 or self.bala.sprite.rect.left > 1000:
                    self.calcul = 0
                    self.contador1 = 0
                    self.bala.sprite.rect.left = 65
                    self.bala.sprite.rect.top = 328
                    self.calcul = 0
                    self.click1 = 0
                    self.click2 = 0
                    self.inclinee2 = 0
            if self.click1 != 0 and self.click2 == 0:
                self.barra.width = contG - self.click1
                if self.barra.width > 20:
                    self.barra.width = 20
            pygame.draw.rect( pantalla, ( 0, 0, 255 ), self.barra )
            if self.calcul == 0:
                self.barra.width = 0
            
            pantalla.blit( self.bala.sprite.image, ( 30, 200 ) )
            #suprimir rotacio de bala
            if dades1.rotb:
                self.bala.sprite.image = pygame.transform.rotate( self.bala.sprite.image, 90 )
            
            #descompte de punts per llançament i suma de contador de disparos
            if self.contador1 == 1:
                dades1.puntos -= self.bala.costepuntos
                dades1.disparos += 1
                
        
        
        def incline( self, rmouse ):
            self.inclinee = 300 - rmouse.top
            if self.inclinee > 38:
                self.inclinee = 38
            if self.inclinee < -38:
                self.inclinee = -38
            pygame.draw.line( pantalla, (150,150,150), (25,328+self.inclinee/2), (65,328-self.inclinee/2), 20)
    
    canyon1 = Canyon( 0, balabasura )
    
    
    class Enemy():
        def __init__( self, vidamax, vida, velocidad, poder, image, aparicio, envenenado, helado, recompensa, exp, cont = 0 ):
            
            self.vidamax = vidamax
            self.vida = vida
            self.velocidad = velocidad
            self.poder = poder
            self.nombre = image
            self.image = pygame.image.load( "images/" + image + '1.png' )
            self.aparicio = aparicio
            self.envenenado = envenenado
            self.helado = helado
            self.recompensa = recompensa
            self.cont = cont
            
            self.imgveneno = pygame.image.load( "images/veneno.png" )
            self.imghielo = pygame.image.load( "images/hielo.png" )
            
            self.sprite = pygame.sprite.Sprite()
            self.sprite.image = self.image
            self.sprite.rect = self.image.get_rect()
            self.sprite.rect.left = 1100
            self.sprite.rect.top = 510 + 60 - self.sprite.rect.height
            self.exp = exp
            
            self.uno = 1
            
            self.numeroim = 1
            
            self.imagestr = image
            
            self.impacto = Sonido( "enemics/" + image )
            
            
        
        def funcionalitat( self, contG, numeroimagen ):
            
            if self.vida < 0:
                self.vida = 0
            #printatge de lenemic
            if contG > self.aparicio:
                pantalla.blit( self.sprite.image, self.sprite.rect )
                #caminar de lenemic
                if self.vida > 0:
                    self.sprite.rect.left -= self.velocidad
            #canvi dimatge de lenemic        
            self.sprite.image = pygame.image.load("images/"+self.imagestr+str(self.numeroim+1)+'.png')
            self.numeroim += 1
            if self.numeroim == numeroimagen - 1:
                self.numeroim = 1
            #si esta mort   apareixera limatge morta i es sumaran els diners convenients
            if self.vida <= 0:
                self.sprite.image = pygame.image.load("images/"+self.imagestr+'5.png')
                dades1.dinero += self.recompensa
                dades1.exp += self.exp
                self.recompensa = 0
                self.exp = 0
                
            #si xoca amb una bala se li resta el dano i senverino o congela optativament
            if self.sprite.rect.colliderect( canyon1.bala.sprite.rect ):
                if self.vida > 0:
                    dades1.impactes += 1
                    self.impacto.reproducir()
                self.vida -= canyon1.bala.dano
                if canyon1.bala.hielo == 'si':
                    self.velocidad -= self.velocidad/2
                    self.helado = 'si'
                if canyon1.bala.veneno == 'si':
                    self.envenenado = 'si'
                if canyon1.bala == balanegra_g and self.vida > 0:
                    self.sprite.rect.left += 40
                    
                if self.vida > 0:
                    canyon1.bala.sprite.rect.left, canyon1.bala.sprite.rect.top = 9999, 9999 
            #si esta enverinat
            if self.envenenado == 'si':
                self.vida -= 1
                if self.vida < 0:
                    self.vida == 0
                if self.vida > 0:
                    pantalla.blit( self.imgveneno, ( self.sprite.rect.left, self.sprite.rect.top - 10 ) )
            #si esta congelat       
            if self.helado == 'si':
                if self.vida > 0:
                    pantalla.blit( self.imghielo, ( self.sprite.rect.left, self.sprite.rect.top - 10 ) )
            #si entra al castell
            if self.sprite.rect.left <= 0:
                dades1.vidas -= self.uno
                self.uno = 0
        
        
            
            
      
    
    
    
    
    
    
    
    
    
    
    
    class Creadormonstres():
        def __init__( self ):
            pass
        
        def creaciomonstres( self, warrior1, bigdemon, fantasmacerdo, skeleton, dgolem, alien,
                             cucaracha, warrior2 ):
                #creacio de monstres!!
                
                self.listaenemigos = []
                self.var1 = 0
                M = open( "log/nivells/monstres" )
                ml = M.readlines()
                self.lista = []
                self.varsuma_m = 0
                for i in ml:
                    self.lista.append( i.split( "," ) )
                
                
                    
                    
                
                
                for i in self.lista:
                    #if dades1.ronda%int(i[11]) == 0:
                    self.varsuma_m += int(i[10])*(dades1.ronda/int(i[11]))
                    if int(i[12]) != 0:
                        if dades1.ronda == int(i[12]):
                            self.varsuma_m = int(i[10])
                            
                    if int(i[13]) != 0:
                        if dades1.ronda % int(i[11]) == 0:
                            self.varsuma_m = int(i[10])
                        
                    for j in range( int(i[9]) + self.varsuma_m ):
                        self.listaenemigos.append( Enemy( int(i[0]), int(i[1]), int(i[2]), int(i[3]), i[4], 
                        random.randrange( int(i[5]), int(i[6]) ), 'no', 'no', int(i[7]), int(i[8]) ) )
                    self.varsuma_m = 0
                
                            
                
                
                
                if dades1.dificultad == "0":
                    self.var1 = - 50
                if dades1.dificultad == "1":
                    self.var1 = 0   
                if dades1.dificultad == "2":
                    self.var1 = 50        
                if dades1.dificultad == "3":
                    self.var1 = 100
                
                for j in self.listaenemigos:
                    j.vida += self.var1
                    if j.vida <= 0:
                        j.vida = 1
                    
     
    
    
    
    creadormonstres1 = Creadormonstres()      
    
    
    
    #
    def nivel( contG, fondo, musica, warrior1, bigdemon, fantasmacerdo, skeleton, dgolem, alien,
               cucaracha, warrior2 ):
        
        dades1.datareload()
        
        creadormonstres1.creaciomonstres( warrior1, bigdemon, fantasmacerdo, skeleton, dgolem, alien,
        cucaracha, warrior2 )
        
        pygame.display.set_caption( "Defend the castle" )
        imagemenu = pygame.image.load( "images/" + fondo + ".png" )
        salir = False
        reloj = pygame.time.Clock()
        contG = 0
        
        click.volumen()
        
        rmouse = pygame.Rect( 0, 0, 10, 10 )
        
        BSO1.detener()
        amb1.detener()
        amb1.reproducir( -1 )
        
    
        while salir != True:
            #suprimir sprites monstres morts
            if dades1.remm:
                for j in creadormonstres1.listaenemigos:
                    if j.vida <= 0:
                        creadormonstres1.listaenemigos.remove( j )
                            
            ( rmouse.left, rmouse.top ) = pygame.mouse.get_pos()
            pantalla.blit( imagemenu, ( 0, 0 ) )
            
            #suprimir canvi de fons
            #if dades1.altf:
                #imagemenu = dades1.cambiarfons()
                
            for event in pygame.event.get():
                if dades1.vidas > 0:
                    if event.type == pygame.QUIT:
                        salir = True
        
                    if event.type == pygame.KEYDOWN:
                        if canyon1.calcul == 0:
                            if event.key == pygame.K_1 and balabasura.num == "1":
                                canyon1.bala = balabasura
                            if event.key == pygame.K_2 and balanegra.num == "1":
                                canyon1.bala = balanegra
                            if event.key == pygame.K_3 and balanegra_g.num == "1":
                                canyon1.bala = balanegra_g 
                            if event.key == pygame.K_4 and balafuego.num == "1":
                                canyon1.bala = balafuego
                            if event.key == pygame.K_5 and balahielo.num == "1":
                                canyon1.bala = balahielo
                            if event.key == pygame.K_6 and balaveneno.num == "1":
                                canyon1.bala = balaveneno
                            if event.key == pygame.K_7 and balalila.num == "1":
                                canyon1.bala = balalila
                            if event.key == pygame.K_8 and balamortal.num == "1":
                                canyon1.bala = balamortal   
                                
                            if event.key == pygame.K_ESCAPE:
                                afirmarsalida()
                                pygame.event.clear()
                            
                            
                            if event.key == pygame.K_F1:
                                liniacomando()
                                
                            if event.key == pygame.K_t:
                                thread.start_new_thread( tienda(), ( 3000, 90 ) )
                                #tienda()
                                
                               
                        
        
                    if event.type == pygame.KEYUP:
                        pass
        
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if dades1.puntos > canyon1.bala.costepuntos:
                                canyon1.click( contG )
                                #carga.reproducir()
                        
        
                    if event.type == pygame.MOUSEBUTTONUP and contG > 10:
                        canyon1.click( contG )
                    
    
            contG += 1
            
            
            pantalla.blit( castleimage, ( -66, 300 ) )
            
            ##################################### funcions enemics ###################################
            for j in creadormonstres1.listaenemigos:
                j.funcionalitat( contG, 5 )     
            ##########################################################################################
            
            ##################################### funcions canyon ####################################
            canyon1.incline( rmouse )
            
            canyon1.disparar( contG, dades1 )
            
            canyon1.incline( rmouse )
            ##########################################################################################
            
            pantalla.blit( castleimage2, ( -66, 300 ) )
            
            dades1.utilitzardades( contG )
            
            acabado = dades1.guardarpartida()
            
            dades1.listabalas()
            
            if acabado == True:
                salir = True
                #variable per fer lequacio per determinar els monstres de cada ronda
                dades1.ronda += 1
                V = dades1.ronda
                nivel( contG, "fondo1"+str(dades1.fondo), "musica", 5 - V / 2, V / 3, V / 7, 10 - V / 2,
                V / 4, V / 2, V / 4, V / 10 )
            if acabado == 'derrota':
                salir = True
                dades1.ronda = 1
                menu()
            
            if dades1.altf:
                imagemenu = dades1.cambiarfons()
                
            reloj.tick( int( dades1.tick ) )
            if salir != True:
                pygame.display.update()
        pygame.quit()
    
    
    
    #
    
    
    # # # # # # # # # # # # # # # # # # # # # ##  #  # # # # # # # ##  # # # # # # # # # #  #
    def menu( BSO = True ):
        pygame.init()
        click.volumen()
        pantalla = pygame.display.set_mode( ( 1000, 600 ) )
        pygame.display.set_caption( "Defend the castle" )
        salir = False
        pygame.display.set_icon(createimg("icon"))
        
        imagemenu = pygame.image.load( "images/menu.png" )
        
        iflecha1 = pygame.image.load( "images/flecha1.png" )
        iflecha2 = pygame.image.load( "images/flecha2.png" )
    
        reloj = pygame.time.Clock()
        
        
    
    
        #variables varies...
        contG = 0
    
        #rectangles
        rmouse = pygame.Rect(0,0,10,10)
        
        r1 = pygame.Rect( 410, 160, 180, 40 )
        r2 = pygame.Rect( 380, 245, 248, 40 )
        r3 = pygame.Rect( 440, 330, 120, 40 )
        r4 = pygame.Rect( 420, 415, 160, 40 )
        r5 = pygame.Rect( 450, 497, 100, 40 )
        
        listarect = [ r1, r2, r3, r4, r5 ]
        
    
    
        for i in listasons:
            if i != BSO1 and i != click:
                i.detener()
        
        if BSO == True:
            BSO1.sound.set_volume( click.volumenfloat )
            BSO1.reproducir( -1 )
        
    
    
        while salir != True:
            pantalla.blit( imagemenu, ( 0, 0 ) )
    
            ( rmouse.left, rmouse.top ) = pygame.mouse.get_pos()
            
            for event in pygame.event.get():
                
                if event.type == pygame.QUIT:
                    salir = True
    
                if event.type == pygame.KEYDOWN:
                    pass
    
                if event.type == pygame.KEYUP:
                    pass
    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    
                    
        
                    if rmouse.colliderect(r1):
                        click.reproducir()
                        controles()
                        
                    if rmouse.colliderect(r2):
                        click.reproducir()
                        dades1.__init__()
                        #nivel( contG, "fondo1", "musica", 5, 0, 0, 10, 0, 0 )
                        V = dades1.ronda
                        supervivencia()
                        
                        
                    if rmouse.colliderect(r3):
                        click.reproducir()
                        tienda()
                        
                    if rmouse.colliderect(r4):
                        click.reproducir()
                        opciones()
                        
                    if rmouse.colliderect(r5):
                        click.reproducir()
                        salir = True
                        
    
    
    
            ###
            
            for i in listarect:
                if rmouse.colliderect( i ):
                    pantalla.blit( iflecha1, ( i.left - 50, i.top ) )
                    pantalla.blit( iflecha2, ( i.left + i.width, i.top ) )
                    
          
    
            contG += 1
            #print contG
            pantalla.blit( dades1.fuenteCR.render( "Copyright(c) 2012 Martí Benito Tintoré.", 0, rojo ), ( 10, 570 ) )
            pantalla.blit( dades1.fuenteCR.render( "    Reservados todos los derechos", 0, rojo ), ( 10, 580 ) )
            
    
                
                
            reloj.tick(20)
            pygame.display.update()
        pygame.quit()
        
        
    
    
    
    def supervivencia():
        pygame.init()
        click.volumen()
        pantalla = pygame.display.set_mode( ( 1000, 600 ) )
        pygame.display.set_caption( "Defend the castle" )
        salir = False
        
        imagemenu = createimg( "supervivencia" )
        
        iflecha1 = pygame.image.load( "images/flecha1.png" )
        iflecha2 = pygame.image.load( "images/flecha2.png" )
    
        reloj = pygame.time.Clock()
    
        #variables varies...
        contG = 0
    
        #rectangles
        rmouse = pygame.Rect(0,0,10,10)
        
        r1 = pygame.Rect( 430, 520, 150, 50 )
        r2 = pygame.Rect( 285, 150, 430, 50 )
        r3 = pygame.Rect( 370, 260, 265, 40 )
        listarect = [ r1, r2, r3 ]
        
    
        while salir != True:
            pantalla.blit( imagemenu, ( 0, 0 ) )
    
            ( rmouse.left, rmouse.top ) = pygame.mouse.get_pos()
            
            for event in pygame.event.get():
                
                if event.type == pygame.QUIT:
                    salir = True
    
    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    
                    
        
                    if rmouse.colliderect(r1):
                        click.reproducir()
                        menu( False )
                    
                    if rmouse.colliderect(r2):
                        click.reproducir()
                        nivel( contG, "fondo11", "musica", 5, 0, 0, 10, 
                               0, 0, 0, 0 )
                    
                    if rmouse.colliderect(r3):
                        click.reproducir()
                        estadisticas()                
    
            contG += 1      
         
            
            for i in listarect:
                if rmouse.colliderect( i ):
                    pantalla.blit( iflecha1, ( i.left - 50, i.top ) )
                    pantalla.blit( iflecha2, ( i.left + i.width, i.top ) )
           
                    
            reloj.tick(20)
            pygame.display.update()
        pygame.quit()
        
    
    def controles():
        pygame.init()
        click.volumen()
        pantalla = pygame.display.set_mode( ( 1000, 600 ) )
        pygame.display.set_caption( "Defend the castle" )
        salir = False
        
        imagemenu = createimg("controles")
        
        iflecha1 = pygame.image.load( "images/flecha1.png" )
        iflecha2 = pygame.image.load( "images/flecha2.png" )
    
        reloj = pygame.time.Clock()
    
        #variables varies...
        contG = 0
    
        #rectangles
        rmouse = pygame.Rect(0,0,10,10)
        
        r1 = pygame.Rect( 410, 520, 150, 50 )
        listarect = [ r1 ]
        
    
        while salir != True:
            pantalla.blit( imagemenu, ( 0, 0 ) )
    
            ( rmouse.left, rmouse.top ) = pygame.mouse.get_pos()
            
            for event in pygame.event.get():
                
                if event.type == pygame.QUIT:
                    salir = True
    
    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    
                    
        
                    if rmouse.colliderect(r1):
                        click.reproducir()
                        menu( False )
    
            contG += 1      
         
            
            for i in listarect:
                if rmouse.colliderect( i ):
                    pantalla.blit( iflecha1, ( i.left - 50, i.top ) )
                    pantalla.blit( iflecha2, ( i.left + i.width, i.top ) )
           
                    
            reloj.tick(20)
            pygame.display.update()
        pygame.quit()
        
    
    def tienda():
        pygame.init()
        imagemenu = createimg( "tienda" )
        salir = False
    
        reloj = pygame.time.Clock()
    
        #variables varies...
    
        contG = 0    
        rmouse = pygame.Rect( 0, 0, 10, 10 )
        rcruz = pygame.Rect( 985, 12, 30, 30 )
    
    
        while salir != True:
            
            dineror = open("log/dades")
            dinero = dineror.readlines()
            dinero = int( dinero[2] )
            dineror.close()
            
            
            
            
            (rmouse.left, rmouse.top ) = pygame.mouse.get_pos()
            for event in pygame.event.get():
                
                if event.type == pygame.QUIT:
                    pygame.quit()
    
    
    
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        salir = True
                            
                    if event.key == pygame.K_t:
                        salir = True
    
    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if rmouse.colliderect( rcruz ):
                        click.reproducir()
                        salir = True
                    for i in listabalas:
                        if rmouse.colliderect( i.spriteb.rect ):
                            if dinero >= i.costedinero:
                                if i.num == "0":
                                    sell.reproducir()
                                    dades1.dinero -= i.costedinero
                                    i.num = "1"
                                    rrr = open( "log/balas", "r" )
                                    balaas = rrr.readline()
                                    #balaas = balaas.split( "/" )
                                    lelj = open( "log/balas", "w" )
                                    lelj.write( balabasura.num+"/"+balanegra.num+"/"+balanegra_g.num+"/"+balafuego.num+
                                                "/"+balahielo.num+"/"+balaveneno.num+"/"+balalila.num+"/"+balamortal.num)
                                    lelj.close()
                                    lelj = open( "log/dades", "w" )
                                    lelj.write( str(dades1.vidas2)+"\n"+str(dades1.puntos2)+"\n"+str(dades1.dinero)+"\n"+str(dades1.nivel)+"\n"+str(dades1.exp) )
                                    lelj.close()
                            else:
                                error.reproducir()
                    
    
    
            contG += 1
            #print contG
            pantalla.blit(imagemenu, (0,0))
            
            for i in listabalas:
                pantalla.blit( i.img, ( i.coord[ 0 ], i.coord[ 1 ] - i.sprite.rect.width / 2 ) )
                pantalla.blit( dades1.fuente.render( "Daño: " + str( i.dano ) + "      Alcance: " + str( i.velocidad / 5 ), 0, azul ), ( i.coord[ 0 ] + 80, i.coord[ 1 ] - 50 ) )
                pantalla.blit( dades1.fuente.render( "Precio: " + str( i.costedinero ), 0, rojo ), ( i.coord[ 0 ] + 80, i.coord[ 1 ] + 30 ) )
                pantalla.blit( dades1.fuente.render( "Coste en puntos: " + str( i.costepuntos ), 0, azul ), ( i.coord[ 0 ] + 80, i.coord[ 1 ] - 30 ) )
                if i.veneno == "si":
                    pantalla.blit( dades1.fuente.render( "( Envenena al enemigo )", 0, verdeo ), ( i.coord[ 0 ] + 80, i.coord[ 1 ] - 10 ) )
                if i.hielo == "si":
                    pantalla.blit( dades1.fuente.render( "( Congela al enemigo )", 0, verdeo ), ( i.coord[ 0 ] + 80, i.coord[ 1 ] - 10 ) )
                if i == balanegra_g:
                    pantalla.blit( dades1.fuente.render( "( Empuja al enemigo )", 0, verdeo ), ( i.coord[ 0 ] + 80, i.coord[ 1 ] - 10 ) )
                
                open9 = open( "log/dades" )
                lel30 = open9.readlines()
                open9.close()
                
                pantalla.blit( dades1.fuente22.render( "$: " + str( lel30[2] ), 0, ( 255, 210, 50 ) ), ( 870, 547 ) )
                if dinero >= i.costedinero:
                    i.spriteb.image = createimg( "a_buy" )
                    if rmouse.colliderect( i.spriteb.rect ):
                        i.spriteb.image = createimg( "a_buy2" )                
                else:
                    i.spriteb.image = createimg( "u_buy" )            
                if i.num == "1":
                    i.spriteb.image = createimg( "sold" )
                
                i.spriteb.rect.left = i.coord[ 0 ] + 220
                i.spriteb.rect.top = i.coord[ 1 ] + 25
                pantalla.blit( i.spriteb.image, i.spriteb.rect )
                
                
            reloj.tick(20)
    
            pygame.display.update()
        
    
    def opciones():
        pygame.init()
        imagemenu = pygame.image.load( "images/opciones.png" )
        salir = False
    
        reloj = pygame.time.Clock()
        
        iflecha1 = pygame.image.load( "images/flecha1.png" )
        iflecha2 = pygame.image.load( "images/flecha2.png" )
        
        
        #430, 217
    
        #variables varies...
    
        contG = 0    
        rmouse = pygame.Rect( 0, 0, 1, 1 )
        rcruz = pygame.Rect( 910, 40, 30, 30 )
        
        
        
        rv1 = pygame.Rect( 430, 218, 25, 10 )
        rv2 = pygame.Rect( 456, 218, 25, 10 )
        rv3 = pygame.Rect( 482, 218, 25, 10 )
        rv4 = pygame.Rect( 508, 218, 25, 10 )
        rv5 = pygame.Rect( 534, 218, 25, 10 )
        
        rvlist = [ rv1, rv2, rv3, rv4, rv5 ]
        rvlist2 = []
        
        rvolver = pygame.Rect( 425, 475, 120, 40 )
        rectformateo = pygame.Rect( 303, 375, 380, 40 )
        rectopti = pygame.Rect( 310, 105, 360, 40 )
        rectdif = pygame.Rect( 350, 290, 270, 40 )
        
        listarect = [ rvolver, rectformateo, rectopti, rectdif ]
        
        vvolreader = open( 'log/conf', 'r' )
        vol22 = vvolreader.readline()
        if vol22 == "0.0":
            rvlist2 = [ rv1 ]
        if vol22 == "0.05":
            rvlist2 = [ rv1, rv2 ]
        if vol22 == "0.3":
            rvlist2 = [ rv1, rv2, rv3 ]
        if vol22 == "0.55":
            rvlist2 = [ rv1, rv2, rv3, rv4 ]
        if vol22 == "0.9":
            rvlist2 = [ rv1, rv2, rv3, rv4, rv5 ]
        #print rvlist2
        vvolreader.close()
    
    
        while salir != True:
            pantalla.blit(imagemenu, ( 0, 0 ) )
            (rmouse.left, rmouse.top ) = pygame.mouse.get_pos()
            for event in pygame.event.get():
                
                if event.type == pygame.QUIT:
                    vvolreader.close()
                    vvolwriter.write( str( click.volumenfloat ) )
                    click.volumen()
                    vvolwriter.close()                
                    salir = True
    
    
    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    vvolwriter = open( 'log/conf', 'w' )
                    
                    
                    if rmouse.colliderect( rcruz ):
                        salir = True
                    if rmouse.colliderect( rv1 ):
                        rvlist2 = [ rv1 ]
                        click.volumenfloat = 0.0
                        click.reproducir()
                    if rmouse.colliderect( rv2 ):
                        rvlist2 = [ rv1, rv2 ]  
                        click.volumenfloat = 0.05
                        click.reproducir()
                    if rmouse.colliderect( rv3 ):
                        rvlist2 = [ rv1, rv2, rv3 ]
                        click.volumenfloat = 0.3
                        click.reproducir()
                    if rmouse.colliderect( rv4 ):
                        rvlist2 = [ rv1, rv2, rv3, rv4 ]   
                        click.volumenfloat = 0.55
                        click.reproducir()
                    if rmouse.colliderect( rv5 ):
                        rvlist2 = [ rv1, rv2, rv3, rv4, rv5 ] 
                        click.volumenfloat = 0.9
                        click.reproducir()
                    
                    if rmouse.colliderect( rvolver ):
                        click.reproducir()
                        vvolreader.close()
                        vvolwriter.write( str( click.volumenfloat ) )
                        click.volumen()
                        vvolwriter.close()
                        menu( False )
                    
                    if rmouse.colliderect( rectopti ):
                        click.reproducir()
                        vvolreader.close()
                        vvolwriter.write( str( click.volumenfloat ) )
                        click.volumen()
                        vvolwriter.close()                    
                        optioptions()
                    
                    if rmouse.colliderect( rectformateo ):
                        click.reproducir()
                        vvolreader.close()
                        vvolwriter.write( str( click.volumenfloat ) )
                        click.volumen()
                        vvolwriter.close()                    
                        confirmformat()
                    
                    if rmouse.colliderect( rectdif ):
                        click.reproducir()
                        vvolreader.close()
                        vvolwriter.write( str( click.volumenfloat ) )
                        click.volumen()
                        vvolwriter.close()                    
                        dificultad()                    
                        
                    vvolwriter.write( str( click.volumenfloat ) )
                    click.volumen()            
    
                    
                       
            for i in rvlist2:
                pygame.draw.rect( pantalla, rojo, i )        
            contG += 1
            #pygame.draw.rect( pantalla, verde, rvolver )
            #pygame.draw.rect( pantalla, verde, rectformateo )
            #print contG
            
            for i in listarect:
                if rmouse.colliderect( i ):
                    pantalla.blit( iflecha1, ( i.left - 50, i.top ) )
                    pantalla.blit( iflecha2, ( i.left + i.width, i.top ) )
            
            reloj.tick(20)
    
            pygame.display.update()
    
    
    
    
    
    def afirmarsalida():
        pygame.init()
        imagemenu = pygame.image.load( "images/afirmarsalir.png" ).convert_alpha()
        salir = False
    
        reloj = pygame.time.Clock()
    
        #variables varies...
    
        contG = 0
        
        #colors
        rojo = ( 255, 0, 0 )
        azul = ( 0, 0, 255 )
        verde = ( 0, 255, 0 )
        negro = ( 0, 0, 0 )
        blanco = ( 255, 255, 255 )
        
        rmouse = pygame.Rect( 0, 0, 10, 10 )
        
        rsi = pygame.Rect( 280, 330, 50, 50 )
        rno = pygame.Rect( 659, 330, 50, 50 )
    
        listarect = [ rsi, rno ]
        
        iflecha1 = pygame.image.load( "images/flecha1.png" )
        iflecha2 = pygame.image.load( "images/flecha2.png" )    
    
    
        while salir != True:
            
            (rmouse.left, rmouse.top ) = pygame.mouse.get_pos()
            for event in pygame.event.get():
                
                if event.type == pygame.QUIT:
                    salir = True
    
    
    
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        salir = True
                            
                    if event.key == pygame.K_t:
                        salir = True
    
    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    #lol = pantalla.get_at( (rmouse.left, rmouse.top) )
                    #print lol
                    if rmouse.colliderect( rsi ):
                        menu()
                    if rmouse.colliderect( rno ):
                        salir = True
            
            for i in listarect:
                if rmouse.colliderect( i ):
                    pantalla.blit( iflecha1, ( i.left - 50, i.top ) )
                    pantalla.blit( iflecha2, ( i.left + i.width, i.top ) )                 
                        
            contG += 1
            #print contG
            pantalla.blit(imagemenu, (0,0))
    
            reloj.tick(20)
    
            pygame.display.update()
    def liniacomando():
        pygame.init()
        imagemenu = pygame.image.load( "images/tienda2.png" )
        salir = False
    
        reloj = pygame.time.Clock()
    
        #variables varies...
    
        contG = 0    
        rmouse = pygame.Rect( 0, 0, 10, 10 )
        rcruz = pygame.Rect( 910, 40, 30, 30 )
        
        cadena = ''
        
        fuente3 = pygame.font.SysFont( "Arial", 24, True, False )
        fuente3_1 = pygame.font.SysFont( "Arial", 16, True, False )
                
        listacadena = []
        
        msn = ''
        msn2 = ''
        msn3 = ''
        
        contupdown = 1
    
    
        while salir != True:
            
            codigo = fuente3.render( "Escribe el comando:  " + cadena, 0, blanco )
            mensaje = fuente3_1.render( msn, 0, blanco )
            mensaje2 = fuente3_1.render( msn2, 0, blanco )
            mensaje3 = fuente3_1.render( msn3, 0, blanco )
            pantalla.blit( codigo, ( 100, 100 ) )
            pantalla.blit( mensaje, ( 100, 300 ) )
            pantalla.blit( mensaje2, ( 100, 320 ) )
            pantalla.blit( mensaje3, ( 100, 340 ) )
            
            (rmouse.left, rmouse.top ) = pygame.mouse.get_pos()
            for event in pygame.event.get():
                
                if event.type == pygame.QUIT:
                    salir = True
    
    
    
                if event.type == pygame.KEYDOWN:
                    #if event.key == pygame.K_ESCAPE:
                        #salir = True
                    if event.key == pygame.K_a:
                        cadena += 'a'
                    if event.key == pygame.K_b:
                        cadena += 'b'
                    if event.key == pygame.K_c:
                        cadena += 'c'
                    if event.key == pygame.K_d:
                        cadena += 'd'                            
                    if event.key == pygame.K_e:
                        cadena += 'e'
                    if event.key == pygame.K_f:
                        cadena += 'f'
                    if event.key == pygame.K_g:
                        cadena += 'g'
                    if event.key == pygame.K_h:
                        cadena += 'h'
                    if event.key == pygame.K_i:
                        cadena += 'i'
                    if event.key == pygame.K_j:
                        cadena += 'j'
                    if event.key == pygame.K_k:
                        cadena += 'k'
                    if event.key == pygame.K_l:
                        cadena += 'l'                            
                    if event.key == pygame.K_m:
                        cadena += 'm'
                    if event.key == pygame.K_n:
                        cadena += 'n'
                    if event.key == pygame.K_o:
                        cadena += 'o'
                    if event.key == pygame.K_p:
                        cadena += 'p'
                    if event.key == pygame.K_q:
                        cadena += 'q'
                    if event.key == pygame.K_r:
                        cadena += 'r'
                    if event.key == pygame.K_s:
                        cadena += 's'
                    if event.key == pygame.K_t:
                        cadena += 't'                            
                    if event.key == pygame.K_u:
                        cadena += 'u'
                    if event.key == pygame.K_v:
                        cadena += 'v'
                    if event.key == pygame.K_w:
                        cadena += 'w'
                    if event.key == pygame.K_x:
                        cadena += 'x'
                    if event.key == pygame.K_y:
                        cadena += 'y'
                    if event.key == pygame.K_z:
                        cadena += 'z'
                    if event.key == pygame.K_SPACE:
                        cadena += ' '
                    if event.key == pygame.K_0:
                        cadena += '0'
                    if event.key == pygame.K_1:
                        cadena += '1'
                    if event.key == pygame.K_2:
                        cadena += '2'
                    if event.key == pygame.K_3:
                        cadena += '3'
                    if event.key == pygame.K_4:
                        cadena += '4'
                    if event.key == pygame.K_5:
                        cadena += '5'
                    if event.key == pygame.K_6:
                        cadena += '6'
                    if event.key == pygame.K_7:
                        cadena += '7'
                    if event.key == pygame.K_8:
                        cadena += '8'
                    if event.key == pygame.K_9:
                        cadena += '9'
                    if event.key == pygame.K_COMMA:
                        cadena += ','
                        
                        
                    if event.key == pygame.K_UP:
                        contupdown += 1
                        consultaregistro = open( 'log/registro', 'r' )
                        listawords = consultaregistro.readline().split('/')
    
                        if len( listawords ) < contupdown:
                            contupdown -= 1
                        cadena = listawords[ len( listawords ) - contupdown ]
                        consultaregistro.close()
                        
                    if event.key == pygame.K_DOWN:
                        contupdown -= 1
                        consultaregistro = open( 'log/registro', 'r' )
                        listawords = consultaregistro.readline().split('/')
    
                        if contupdown == 0:
                            contupdown += 1
                        cadena = listawords[ len( listawords ) - contupdown ]
                        consultaregistro.close()
                        
                    
                        
                    if event.key == pygame.K_BACKSPACE:
                        cadena = cadena[ 0:-1 ]
                    
                    if event.key == pygame.K_RETURN:
                        msn = ''
                        msn2 = ''
                        msn3 = ''
                        listacadena = cadena.split( ',' )
                        contupdown = 1
                        
                        writer = open( 'log/registro', 'a' )
                        writer.write( cadena + '/' )
                        writer.close()
                                      
                        try:
                            if listacadena[ 0 ] == 'dinero':
                                dades1.dinero = int( listacadena[ 1 ] )
                                msn = 'Ahora tienes ' + listacadena[ 1 ] + ' de dinero'
                                
                            elif listacadena[ 0 ] == 'puntos':
                                dades1.puntos = int( listacadena[ 1 ] )
                                msn = 'Ahora tienes ' + listacadena[ 1 ] + ' puntos'
                                
                            elif listacadena[ 0 ] == 'nivel':
                                dades1.nivel = int( listacadena[ 1 ] )
                                msn = 'Ahora eres nivel ' + listacadena[ 1 ]
                                
                            elif listacadena[ 0 ] == 'ronda':
                                dades1.ronda = int( listacadena[ 1 ] )
                                msn = 'Ahora vas por la ronda ' + listacadena[ 1 ]
                                
                            elif listacadena[ 0 ] == 'vidas':
                                dades1.vidas = int( listacadena[ 1 ] )
                                msn = 'Ahora tienes ' + listacadena[ 1 ] + ' vidas'
                                
                            elif listacadena[ 0 ] == 'guardar':
                                writer = open( 'log/dades', 'w' )
                                writer.write( str( str( dades1.vidas2 ) + '\n' + str( dades1.puntos2 ) + '\n' + str( dades1.dinero ) + '\n' + str( dades1.nivel ) + '\n' + str( dades1.exp ) ) )
                                writer.close()
                                msn = 'Has guardado los datos correctamente'
                                
                            elif listacadena[ 0 ] == 'matar':
                                if cadena == 'matar':
                                    for j in creadormonstres1.listaenemigos:
                                        j.vida = 0
                                    msn = 'Has matado todos los monstruos'
                                else:
                                    for j in creadormonstres1.listaenemigos:
                                        if j.nombre == listacadena[ 1 ]:
                                            j.vida = 0
                                            msn = 'Has matado a los ' + j.nombre
                                            
                            elif listacadena[ 0 ] == 'velocidad':
                                dades1.tick = listacadena[ 1 ]
                                msn = 'La velocidad de ejecucion ahora es de ' + dades1.tick
                                
                            elif listacadena[ 0 ] == 'desbloquear':
                                for i in listabalas:
                                    if i.nombre == listacadena[ 1 ]:
                                        i.num = "1"
                                        msn = 'Se ha desbloqueado la bala: "' + i.nombre + '"'
                                        lelj = open( "log/balas", "w" )
                                        lelj.write( balabasura.num+"/"+balanegra.num+"/"+balanegra_g.num+"/"+balafuego.num+
                                                    "/"+balahielo.num+"/"+balaveneno.num+"/"+balalila.num+"/"+balamortal.num)
                                        lelj.close()                                 
                                        
                
                            elif listacadena[ 0 ] == 'ayuda':
                                if cadena == 'ayuda':
                                    msn = 'Comandos: ayuda, dinero, puntos, nivel, ronda, vidas, guardar, matar, velocidad, desbloquear'
                                    msn2 = 'Escribe "ayuda,"comando"" para recibir informacion de "comando"'
                                else:
                                    if listacadena[ 1 ] == 'ayuda':
                                        msn = 'ayuda,"comando" (da informacion sobre "comando")'
                                    if listacadena[ 1 ] == 'dinero':
                                        msn = 'dinero,"cantidad" (establece "cantidad" de dinero)'
                                    if listacadena[ 1 ] == 'puntos':
                                        msn = 'puntos,"cantidad" (establece "cantidad" de puntos)'
                                    if listacadena[ 1 ] == 'nivel':
                                        msn = 'nivel,"nivel" (establece el nivel "nivel")'
                                    if listacadena[ 1 ] == 'ronda':
                                        msn = 'ronda,"numeroronda" (establece "numeroronda" por la que se va)'
                                    if listacadena[ 1 ] == 'vidas':
                                        msn = 'vidas,"cantidad" (establece "cantidad" de vidas)'
                                    if listacadena[ 1 ] == 'guardar':
                                        msn = 'guardar (guarda el dinero, el nivel y la experiencia)'
                                    if listacadena[ 1 ] == 'matar':
                                        msn = 'matar,"nombremonstruo" (mata a los "nombremonstruo"s) o matar (mata todos los monstruos)'
                                        msn2 = 'monstruos: warrior1, skeleton, bigdemon, dgolem, fantasmacerdo'
                                    if listacadena[ 1 ] == 'velocidad':
                                        msn = 'velocidad,"numerovelocidad" (cambia la velocidad de ejecucion del programa a "numerovelocidad")'
                                    if listacadena[ 1 ] == 'desbloquear':
                                        msn = 'desbloquear,"nombrebala" (desbloquea la "nombrebala")'
                                        msn2 = 'balas: balabasura, balanegra, balanegra_g, balafuego, balahielo, balaveneno, balalila, balamortal'
                            elif True:     
                                for i in parida1.listainsultos:
                                    if listacadena[ 0 ] == i:
                                        cacota = random.randrange( 0, len( parida1.respuestas) )
                                        cacota2 = parida1.respuestas[ cacota ]
                                        msn = cacota2                        
                            else:
                                msn = 'Codigo invalido'
                            cadena = ''
                            
                        except:
                            msn = 'Argumento invalido'
                            cadena = ''
                            
                
                
                    if event.key == pygame.K_F1:
                        salir = True            
                        
                        
                            
                            
    
    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if rmouse.colliderect( rcruz ):
                        salir = True
                    pass
    
    
            contG += 1
            #print contG
            pantalla.blit(imagemenu, (0,0))
    
            reloj.tick(20)
    
            pygame.display.update()
    def optioptions():
        pygame.init()
        click.volumen()
        pantalla = pygame.display.set_mode( ( 1000, 600 ) )
        pygame.display.set_caption( "Defend the castle" )
        salir = False
        
        iflecha1 = pygame.image.load( "images/flecha1.png" )
        iflecha2 = pygame.image.load( "images/flecha2.png" )    
        
        imagemenu = createimg("optioptions")
        
        reader1 = open( "log/antilag" )
        config = reader1.readline().split( "/" )
        reader1.close()
        
    
        reloj = pygame.time.Clock()
    
        #variables varies...
        contG = 0
    
        #rectangles
        rmouse = pygame.Rect( 0, 0, 10, 10 )
        
        rvolver = pygame.Rect( 420, 540, 135, 32 )
        
        r1 = pygame.Rect( 882, 55, 30, 30 )
        r2 = pygame.Rect( 882, 155, 30, 30 )
        r3 = pygame.Rect( 882, 260, 30, 30 )
        
        rlist = [ rvolver ]
        rlist2 = [ r1, r2, r3 ]
        var1 = False
        
    
        while salir != True:
            pantalla.blit( imagemenu, ( 0, 0 ) )
    
            ( rmouse.left, rmouse.top ) = pygame.mouse.get_pos()
            
            for event in pygame.event.get():
                
                if event.type == pygame.QUIT:
                    writer1 = open( "log/antilag", "w" )
                    writer1.write( config[ 0 ] + "/" + config[ 1 ] + "/" + config[ 2 ] )
                    writer1.close()
                    salir = True
                    
                if event.type == pygame.KEYDOWN:
                    pass
    
    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if rmouse.colliderect( rvolver ):
                        click.reproducir()
                        writer1 = open( "log/antilag", "w" )
                        writer1.write( config[ 0 ] + "/" + config[ 1 ] + "/" + config[ 2 ] )
                        writer1.close()                    
                        opciones()
                        
                    if rmouse.colliderect( r1 ):
                        click3.reproducir()
                        if config[ 0 ] == "0":
                            config[ 0 ] = "1"
                        else:
                            config[ 0 ] = "0"
                            
                    if rmouse.colliderect( r2 ):
                        click3.reproducir()
                        if config[ 1 ] == "0":
                            config[ 1 ] = "1"
                        else:
                            config[ 1 ] = "0"
                            
                    if rmouse.colliderect( r3 ):
                        click3.reproducir()
                        if config[ 2 ] == "0":
                            config[ 2 ] = "1" 
                        else:
                            config[ 2 ] = "0"
        
            
            for i in rlist:
                if rmouse.colliderect( i ) and var1 == False:
                    pantalla.blit( iflecha1, ( i.left - 50, i.top ) )
                    pantalla.blit( iflecha2, ( i.left + i.width, i.top ) )
            
            #for i in rlist2:
                #pygame.draw.rect( pantalla, rojo, i )
            
            if config[ 0 ] == "0":
                pygame.draw.rect( pantalla, rojo, r1 )
            
            if config[ 1 ] == "0":
                pygame.draw.rect( pantalla, rojo, r2 )
                
            if config[ 2 ] == "1":
                pygame.draw.rect( pantalla, rojo, r3 )        
            
            
    
            contG += 1         
                
            reloj.tick(20)
            pygame.display.update()
        pygame.quit()
        
        
    def confirmformat():
        pygame.init()
        click.volumen()
        pantalla = pygame.display.set_mode( ( 1000, 600 ) )
        pygame.display.set_caption( "Defend the castle" )
        salir = False
        
        iflecha1 = pygame.image.load( "images/flecha1.png" )
        iflecha2 = pygame.image.load( "images/flecha2.png" )    
        
        imagemenu = createimg("formateoc")
        
        iflecha1 = pygame.image.load( "images/flecha1.png" )
        iflecha2 = pygame.image.load( "images/flecha2.png" )
    
        reloj = pygame.time.Clock()
    
        #variables varies...
        contG = 0
    
        #rectangles
        rmouse = pygame.Rect(0,0,10,10)
        
        rsi = pygame.Rect( 255, 380, 80, 60 )
        rno = pygame.Rect( 670, 380, 80, 60 )
        
        rlist = [ rsi, rno ]
        var1 = False
        
    
        while salir != True:
            pantalla.blit( imagemenu, ( 0, 0 ) )
    
            ( rmouse.left, rmouse.top ) = pygame.mouse.get_pos()
            
            for event in pygame.event.get():
                
                if event.type == pygame.QUIT:
                    salir = True
                    
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        salir = True
    
    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if rmouse.colliderect( rsi ) and var1 == False:
                        click.reproducir()
                        
                        writer = open("log/conf", 'w')
                        writer.write( "0.05" )
                        writer.close()
                        writer = open("log/balas", 'w')
                        writer.write( "1/0/0/0/0/0/0/0" )
                        writer.close()
                        writer = open("log/registro", 'w')
                        writer.write( "" )
                        writer.close()
                        writer = open("log/dades", 'w')
                        writer.write( "3\n10\n0\n0\n0" )
                        writer.close()   
                        writer = open("log/antilag", 'w')
                        writer.write( "1/1/0" )
                        writer.close()
                        writer = open("log/dif", 'w')
                        writer.write( "1" )
                        writer.close()
                        writer = open("log/records", 'w')
                        writer.write( "0\n0\n0\n0" )
                        writer.close()
                        
                        for i in os.listdir( "log/monstres" ):
                            os.remove( "log/monstres/"+i )
                            
                        
                        imagemenu = createimg( "formateof" )
                        var1 = True
                        
                        
                        
                    if rmouse.colliderect( rno ) and var1 == False:
                        click.reproducir()
                        opciones()
                    
        
            
            for i in rlist:
                if rmouse.colliderect( i ) and var1 == False:
                    pantalla.blit( iflecha1, ( i.left - 50, i.top ) )
                    pantalla.blit( iflecha2, ( i.left + i.width, i.top ) )        
    
            contG += 1         
                
            reloj.tick(20)
            pygame.display.update()
        pygame.quit()
        os.popen( "Defendthecastle.exe" )

        
    def dificultad():
        pygame.init()
        click.volumen()
        pantalla = pygame.display.set_mode( ( 1000, 600 ) )
        pygame.display.set_caption( "Defend the castle" )
        salir = False
        
        iflecha1 = pygame.image.load( "images/flecha1.png" )
        iflecha2 = pygame.image.load( "images/flecha2.png" )    
        
        imagemenu = createimg( "dificultad" )
        
        
        
        
    
        reloj = pygame.time.Clock()
    
        #variables varies...
        contG = 0
    
        #rectangles
        rmouse = pygame.Rect( 0, 0, 10, 10 )
        
        rvolver = pygame.Rect( 420, 540, 135, 32 )
        
        r1 = pygame.Rect( 733, 111, 30, 30 )
        r2 = pygame.Rect( 733, 211, 30, 30 )
        r3 = pygame.Rect( 733, 315, 30, 30 )
        r4 = pygame.Rect( 733, 419, 30, 30 )
        
        rlist = [ rvolver ]
        rlist2 = [ r1, r2, r3, r4 ]
        var1 = False
        
        rr = open( "log/dif" )
        config = rr.readline()
        rr.close()
        
    
        while salir != True:
            pantalla.blit( imagemenu, ( 0, 0 ) )
    
            ( rmouse.left, rmouse.top ) = pygame.mouse.get_pos()
            
            for event in pygame.event.get():
                
                if event.type == pygame.QUIT:
                    salir = True
                    
                if event.type == pygame.KEYDOWN:
                    pass
    
    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    
                    if rmouse.colliderect( rvolver ):
                        click.reproducir()
                        dades1.dificultad = config
                        opciones()
                        
                    if rmouse.colliderect( r1 ):
                        click3.reproducir()
                        config = "0"
                        ww = open( "log/dif", 'w' )
                        ww.write( config )
                        ww.close()
                        
                            
                    if rmouse.colliderect( r2 ):
                        click3.reproducir()
                        config = "1"
                        ww = open( "log/dif", 'w' )
                        ww.write( config )
                        ww.close()
                        
                            
                    if rmouse.colliderect( r3 ):
                        click3.reproducir()
                        config = "2"
                        ww = open( "log/dif", 'w' )
                        ww.write( config )    
                        ww.close()
                    
                    
                    if rmouse.colliderect( r4 ):
                        click3.reproducir()
                        config = "3"
                        ww = open( "log/dif", 'w' )
                        ww.write( config )
                        ww.close()
                        
        
            
            for i in rlist:
                if rmouse.colliderect( i ) and var1 == False:
                    pantalla.blit( iflecha1, ( i.left - 50, i.top ) )
                    pantalla.blit( iflecha2, ( i.left + i.width, i.top ) )
            
            #for i in rlist2:
                #pygame.draw.rect( pantalla, rojo, i )
            
            if config == "0":
                pygame.draw.rect( pantalla, rojo, r1 )
            
            if config == "1":
                pygame.draw.rect( pantalla, rojo, r2 )
                
            if config == "2":
                pygame.draw.rect( pantalla, rojo, r3 )
            
            if config == "3":
                pygame.draw.rect( pantalla, rojo, r4 )        
            
            
    
            contG += 1         
                
            reloj.tick(20)
            pygame.display.update()
        pygame.quit()    
    
    def estadisticas():
        pygame.init()
        imagemenu = createimg( "estadisticas" )
        salir = False
    
        reloj = pygame.time.Clock()
    
        #variables varies...
    
        contG = 0    
        rmouse = pygame.Rect( 0, 0, 10, 10 )
        rcruz = pygame.Rect( 985, 12, 30, 30 )
        
        rondamax = open( "log/records" ).readlines()[ 0 ]
        maxracha = open( "log/records" ).readlines()[ 1 ]
        try:
            punteria = ( float(open( "log/records" ).readlines()[ 3 ]) / int(open( "log/records" ).readlines()[ 2 ]))*100.0
        except:
            punteria = 0
        punteria = str(int( punteria ))
        matats = 0
        for i in os.listdir( "log/monstres" ):
            matats += int(open( "log/monstres/"+i ).readline())
        matats = str(matats)
        
        bola1 = createimg( "bola1" )
        barra1 = createimg( "barra1" )
        
        llrect = (dades1.exp/float(dades1.lvlup))*100
        
        llrect = (llrect*310)/100
        
        #print llrect
        
        var = 30
        var2 = 380
        cont1 = 0
        cont2 = 0
        
        
        while salir != True:
            
            
            (rmouse.left, rmouse.top ) = pygame.mouse.get_pos()
            for event in pygame.event.get():
                
                if event.type == pygame.QUIT:
                    pygame.quit()
    
    
    
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        salir = True
                            
                    if event.key == pygame.K_t:
                        salir = True
    
    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if rmouse.colliderect( rcruz ):
                        click.reproducir()
                        salir = True
            
            txtnivel = str(dades1.nivel)
            if dades1.nivel < 10:
                txtnivel = "0"+str(txtnivel)
    
    
            contG += 1
            #print contG
            pantalla.blit(imagemenu, (0,0))
    
            pantalla.blit( barra1, ( 290, 10 ) )
            pygame.draw.rect( pantalla, verde, pygame.Rect( 350, 31, llrect, 20 ) )
            pantalla.blit( bola1, ( 290, 10 ) )
            
            pantalla.blit( dades1.fuente.render( "Precisión de disparo: " + punteria + "%", 0, rojo ), ( 360, 80 ) )
            pantalla.blit( dades1.fuente.render( "Total de enemigos eliminados: " + matats, 0, rojo ), ( 330, 120 ) )
            pantalla.blit( dades1.fuente.render( "Máxima racha de enemigos eliminados: " + maxracha, 0, rojo ), ( 280, 160 ) )
            pantalla.blit( dades1.fuente.render( "Máxima ronda completada: " + rondamax, 0, rojo ), ( 342, 200 ) )
            pantalla.blit( dades1.fuentenum.render( txtnivel, 0, negro ), ( 308, 17 ) )
            pantalla.blit( dades1.fuente.render( str(dades1.exp)+"/"+str(dades1.lvlup), 0, negro ), ( 455, 28 ) )
            
            pantalla.blit( dades1.fuente69.render( "Monstruos eliminados", 0, rojoo ), ( 310, 270 ) )
            
            for i in os.listdir( "log/monstres" ):
                pantalla.blit( dades1.fuente.render( i+": "+str(open("log/monstres/"+i).readline()), 0, rojoo ), ( var+cont1*250, var2+cont2*50 ) )
                cont1 += 1
                if cont1 % 4 == 0:
                    cont1 = 0
                    cont2 += 1
            cont1 = 0
            cont2 = 0
                
            
            
            
                
                
            reloj.tick(20)
    
            pygame.display.update()
            
            
            
    
    
    menu()

except:
    pass
