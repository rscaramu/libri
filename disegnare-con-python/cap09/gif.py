from fotogrammi import fotogramma

fps = 12                 # fotogrammi al secondo
secondi = 2              # durata
n = fps * secondi        # 24 fotogrammi

serie = [fotogramma(i, n) for i in range(n)]

serie[0].save("animazione.gif", save_all=True,
              append_images=serie[1:], duration=1000 // fps, loop=0)
