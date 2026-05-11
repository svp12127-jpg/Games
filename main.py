print("WELCOME!")
print("--------")

import random
import pygame

dc = {}
df = {}


#checking for winning condition
def checkwin(p1, p2):

  #horizontal win
  for p in range(6):
    for q in range(3):
      if p1 in board[p][q] and p1 in board[p][q + 1] and p1 in board[p][
          q + 2] and p1 in board[p][q + 3]:
        print(name1, "wins!")
        dc[name1] += 1
        dc[name2] += 0
        return True
      elif p2 in board[p][q] and p2 in board[p][q + 1] and p2 in board[p][
          q + 2] and p2 in board[p][q + 3]:
        print(name2, "wins!")
        dc[name2] += 1
        dc[name1] += 0
        return True

  #vertical win
  for p in range(3):
    for q in range(6):
      if p1 in board[p][q] and p1 in board[p + 1][q] and p1 in board[
          p + 2][q] and p1 in board[p + 3][q]:
        print(name1, "wins!")
        dc[name1] += 1
        dc[name2] += 0
        return True
      elif p2 in board[p][q] and p2 in board[p + 1][q] and p2 in board[
          p + 2][q] and p2 in board[p + 3][q]:
        print(name2, "wins!")
        dc[name2] += 1
        dc[name1] += 0
        return True

  #diagonal win (1st diagonal)
  for p in range(3):
    for q in range(3):
      if p1 in board[p][q] and p1 in board[p + 1][q + 1] and p1 in board[
          p + 2][q + 2] and p1 in board[p + 3][q + 3]:
        print(name1, "wins!")
        dc[name1] += 1
        dc[name2] += 0
        return True
      elif p2 in board[p][q] and p2 in board[p + 1][q + 1] and p2 in board[
          p + 2][q + 2] and p2 in board[p + 3][q + 3]:
        print(name2, "wins!")

        dc[name2] += 1
        dc[name1] += 0
        return True

  #diagonal win (2nd diagonal)
  for p in range(3):
    for q in range(5, -1, -1):
      if p1 in board[p][q] and p1 in board[p + 1][q - 1] and p1 in board[
          p + 2][q - 2] and p1 in board[p + 3][q - 3]:
        print(name1, "wins!")
        dc[name1] += 1
        dc[name2] += 0
        return True
      elif p2 in board[p][q] and p2 in board[p + 1][q - 1] and p2 in board[
          p + 2][q - 2] and p2 in board[p + 3][q - 3]:
        print(name2, "wins!")
        dc[name2] += 1
        dc[name1] += 0
        return True


while True:
  print("What would you like to play?")
  print("1.CONNECT 4\n2.FLAPPY BIRD\n3.CHECK SCORES\n4.QUIT")
  print("---------")
  choice = eval(input("Enter your choice:"))

  if choice == 1:
    print()
    print("CONNECT 4")
    print("---------")

    name1 = input("Player 1, enter your name:")
    name2 = input("Player 2, enter your name:")

    if name1 not in dc:
      dc[name1] = 0

    if name2 not in dc:
      dc[name2] = 0

    x = True
    while x == True:
      print("GAME STARTS")

      #creating the game board
      print("------------------")
      rows = 6
      columns = 6
      board = []
      for _i in range(rows):
        l = []
        for _j in range(columns):
          l.append("")
        board.append(l)

      #choosing the colours
      while True:
        print("Pick your token:")
        print("1.🔴\n2.🟡\n3.🔵\n4.🟢")
        p1 = input("Enter the colour of player 1:")
        if p1 == "1":
          p1 = "🔴"
        elif p1 == "2":
          p1 = "🟡"
        elif p1 == "3":
          p1 = "🔵"
        elif p1 == "4":
          p1 = "🟢"
        else:
          print("Invalid input. Please try again.")
          continue
        break
      while True:
        p2 = input("Enter the colour of player 2:")
        if p2 == "1" and p1 != "1":
          p2 = "🔴"
        elif p2 == "3" and p1 != "3":
          p2 = "🔵"
        elif p2 == "4" and p1 != "4":
          p2 = "🟢"
        elif p2 == "2" and p1 != "2":
          p2 = "🟡"
        else:
          print("Invalid choice, try again")
          continue
        break
      print(name1, ":", p1)
      print(name2, ":", p2)

      #printing the game board
      while True:
        print("  0     1     2     3     4     5   ")
        for i in range(rows):
          print("------+-----+-----+-----+-----+-----+")
          print("|", end="")
          for j in range(columns):
            print(board[i][j], end="")
            if board[i][j] == p1 or board[i][j] == p2:
              print("   |", end="")
            else:
              print("     |", end="")
          print()
        print("------+-----+-----+-----+-----+-----+")

        #players entering location
        while True:
          loc1 = (eval(input("PLAYER 1:Enter the column number of the disc:")))
          if loc1 > 5 or loc1 < 0:
            print("Invalid choice, enter a number between 0 and 5")
            continue
          else:
            break

        while True:
          loc2 = (eval(input("PLAYER 2:Enter column number of the disc:")))
          if loc2 > 5 or loc2 < 0:
            print("Invalid choice, enter a number between 0 and 5")
            continue
          else:
            break

        for i in range(5, -1, -1):
          if board[i][loc1] == "":
            b = i
            break
        board[b][loc1] = p1
        for i in range(5, -1, -1):
          if board[i][loc2] == "":
            b = i
            break
        board[b][loc2] = p2

        #checking for win
        if checkwin(p1, p2) == True:

          #printing the game board
          print("  0     1     2     3     4     5   ")
          for i in range(rows):
            print("------+-----+-----+-----+-----+-----+")
            print("|", end="")
            for j in range(columns):
              print(board[i][j], end="")
              if board[i][j] == p1 or board[i][j] == p2:
                print("   |", end="")
              else:
                print("     |", end="")
            print()
          print("------+-----+-----+-----+-----+-----+")
          x = False
          break

  elif choice == 2:
    print("FLAPPY BIRD")
    print("---------")
    score = 0
    y = True

    while y == True:
      p = input("Enter player's name")
      print("GAME STARTS\nCLICK THE SCREEN NOW")
      flag = "green"

      # Constants
      df[p] = score
      WIDTH, HEIGHT = 600, 512
      FPS = 32

      #background
      background = pygame.image.load("background.jpg")
      bird = pygame.image.load("bird1.png")
      pipe = pygame.image.load("pipe.png")
      game_over = pygame.image.load("go2.jpg")
      game_start = pygame.image.load("game_starts.png")

      # Colors
      COLOUR = (13, 189, 16)

      # Bird
      bird_size = 30
      bird_x = 100
      bird_y = 100 - bird_size // 2
      bird_velocity = 0
      gravity = 0.5
      jump = -10

      def display_bird(x, y):
        screen.blit(bird, (x, y))

      # Pipe
      pipe_width = 50
      pipe_height = random.randint(100, HEIGHT - 200)
      pipe_x = WIDTH
      pipe_speed = 5
      pipe_gap = 150

      # Create the screen
      screen = pygame.display.set_mode((WIDTH, HEIGHT))
      pygame.display.set_caption("Flappy Bird")
      screen.blit(game_start, (0, 0))
      pygame.display.update()
      pygame.time.delay(2000)

      # Clock to control the frame rate
      clock = pygame.time.Clock()

      # Main Game loop
      while True:
        for event in pygame.event.get():
          if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            bird_velocity += jump

        #drawing background
        screen.fill((0, 0, 0))  #clears the start screen
        screen.blit(background, (0, 0))

        # Move bird
        bird_velocity += gravity
        bird_y += bird_velocity
        display_bird(bird_x, bird_y)

        # Move pipe
        pipe_x -= pipe_speed

        if pipe_x < 0:
          pipe_x = WIDTH
          pipe_height = random.randint(100, HEIGHT - 200)
          # scores
          score += 1

        # Draw pipes
        pygame.draw.rect(screen, COLOUR, (pipe_x, 0, pipe_width, pipe_height))
        pygame.draw.rect(screen, COLOUR,
                         (pipe_x, pipe_height + pipe_gap, pipe_width,
                          HEIGHT - pipe_height - pipe_gap))

        # Update the display
        pygame.display.flip()

        # Cap the frame rate
        clock.tick(FPS)

        # Check for collisions
        if bird_y < 0 or bird_y > HEIGHT - bird_size:
          print("Score:", score)
          df[p] += score
          pygame.time.delay(1500)
          screen.blit(game_over, (0, 0))
          pygame.display.update()
          pygame.time.delay(3000)
          print("GAME OVER")
          y = False
          pygame.quit()
          break

        if pipe_x < bird_x + bird_size < pipe_x + pipe_width and \
               not (pipe_height < bird_y < pipe_height + pipe_gap):
          print("Score:", score)
          df[p] += score
          pygame.time.delay(1500)
          screen.blit(game_over, (0, 0))
          pygame.display.update()
          pygame.time.delay(3000)
          print("GAME OVER")
          y = False
          pygame.quit()
          break

  elif choice == 3:
    print("1. Connect 4\n2. Flappy bird\n")
    c = int(input("Enter choice"))

    while c == 1:
      for k in dc:
        print(k, ":", dc[k])
      break

    while c == 2:
      print("FLAPPY BIRD NEW SCORE")
      for k in df:
        print(k, ":", df[k])
      break

  elif choice == 4:
    print("Thank you for playing")
    break
  else:
    print("INVALID CHOICE\nCHOOSE AGAIN")
    print("-----------------")
