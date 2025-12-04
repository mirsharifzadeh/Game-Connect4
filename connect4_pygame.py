import pygame

def clear_grid(grd):
    """
    Removes the elements of list and makes it empty
    :param grd: two-dimensional list
    :type grd: list
    :return: empty two-dimensional list
    """
    for i in range(0, 6):

        for j in range(0, 7):

            grd[i][j].clear()

def is_full(grd):
    """
    Checks the list if it's full or not
    :param grd: 2D list
    :type grd: list
    :return: Boolean according to checking the grid
    """
    for i in range(6):
        for j in range(7):
            if not grd[i][j]:
                return False
    return True

rows = 6
cols = 7

grid = [[[] for _ in range(cols)] for _ in range(rows)]

red_point = 0
yellow_point = 0

ROW_Y_POSITIONS = [126, 206, 286, 366, 446, 526]
COLUMN_X_POSITIONS = [15, 105, 195, 285, 375, 465, 555]

def check_row_red(grd):
    """
    Checks the 2D list and find the row with four "*"
    :param grd: 2D list
    :type grd: list
    :return: True or False
    """
    for i in range(0, 6):

        for j in range(0, 4):

            if grd[i][j:j+4] == [['*'], ['*'], ['*'], ['*']]:
                return True

    return None

def check_row_yel(grd):
    """
    Checks the 2D list and find the row with four "O"
    :param grd: 2D list
    :type grd: list
    :return: True or False
    """
    for i in range(0, 6):

        for j in range(0, 4):

            if grd[i][j:j + 4] == [['O'], ['O'], ['O'], ['O']]:
                return True

    return None

def check_col_red(grd):
    """
    Checks the 2D list and find the column with four "*"
    :param grd: 2D list
    :type grd: list
    :return: True or False
    """
    for j in range(0, 7):
        red = 0
        for i in range(0, 6):

            if grd[i][j] == ['*']:

                red += 1
                if red == 4:
                    return True

            else:
                red = 0
    return None

def check_col_yel(grd):
    """
    Checks the 2D list and find the column with four "O"
    :param grd: 2D list
    :type grd: list
    :return: True or False
    """
    for j in range(0, 7):
        yel = 0
        for i in range(0, 6):

            if grd[i][j] == ['O']:

                yel += 1
                if yel == 4:
                    return True

            else:
                yel = 0

    return None

def check_x_right_red(grd):
    """
    Checks the 2D list and find the cross from right side with four "*"
    :param grd: 2D list
    :type grd: list
    :return: True or False
    """
    for i in range(3, 6):
        for j in range(0, 4):
            m = 0
            for k in range(0, 4):
                if grd[i-k][j+k] == ['*']:
                    m += 1

            if m == 4:

                return True

    return None

def check_x_right_yellow(grd):
    """
    Checks the 2D list and find the cross from right side with four "O"
    :param grd: 2D list
    :type grd: list
    :return: True or False
    """
    for i in range(3, 6):
        for j in range(0, 4):
            m = 0
            for k in range(0, 4):
                if grd[i - k][j + k] == ['O']:
                    m += 1

            if m == 4:
                return True

    return None

def check_x_left_red(grd):
    """
    Checks the 2D list and find the cross from left side with four "*"
    :param grd: 2D list
    :type grd: list
    :return: True or False
    """
    for i in range(5, 2, -1):
        for j in range(6, 2, -1):
            m = 0
            for k in range(0, 4):
                if grd[i - k][j - k] == ['*']:
                    m += 1

            if m == 4:
                return True

    return None

def check_x_left_yellow(grd):
    """
    Checks the 2D list and find the cross from left side with four "O"
    :param grd: 2D list
    :type grd: list
    :return: True or False
    """
    for i in range(5, 2, -1):
        for j in range(6, 2, -1):
            m = 0
            for k in range(0, 4):
                if grd[i - k][j - k] == ['O']:
                    m += 1

            if m == 4:
                return True

    return None

def get_row(col, grd):
    """
    Checks the index of empty row
    :param grd: 2D list
    :param col: Number of column from 2D list
    :type grd: list
    :type col: integer
    :return:
    """
    for i in range(rows-1, -1, -1):
        if not grd[i][col]:
            return i

    return None

pygame.init()

width = 640
height = 600
value_1 = 5
FPS = 30
selected_col = 0

clock = pygame.time.Clock()

window = pygame.display.set_mode((width, height))
pygame.display.set_caption('Connect4')

board_1 = pygame.image.load('images/Connect4Board.png')
board_1_coord = board_1.get_rect()
board_1_coord.topleft = (0,120)

circle_red = pygame.image.load('images/circle-70.png')
circle_red_coord = circle_red.get_rect()
circle_red_coord.topleft = (50, 40)

circle_yellow = pygame.image.load('images/circle_yellow.png')
circle_yellow_coord = circle_yellow.get_rect()
circle_yellow_coord.topleft = (50,40)

font_1 = pygame.font.SysFont('consolas', 72)
text_red = font_1.render("Red Wins!", True, (255, 0, 0))
text_red_coord = text_red.get_rect()
text_red_coord.center = (width//2, height//2)
text_yellow = font_1.render('Yellow Wins!', True, (255, 255, 0))
text_yellow_coord = text_yellow.get_rect()
text_yellow_coord.center = (width//2, height//2)

font_2 = pygame.font.SysFont('consolas', 30)
text_again = font_2.render('Press Enter to play again...', True, (255, 255, 255))
text_again_coord = text_again.get_rect()
text_again_coord.center = (width//2+5, height//2 + 60)

font_3 = pygame.font.SysFont('consolas', 20)
score_red = font_3.render('Red Points: {}'.format(red_point), True, (255, 255, 255))
score_red_coord = score_red.get_rect()
score_red_coord.topleft = (5, 5)

score_yellow = font_3.render('Yellow Points: {}'.format(yellow_point), True, (255, 255, 255))
score_yellow_coord = score_yellow.get_rect()
score_yellow_coord.topleft = (455, 5)

text_draw = font_1.render("Draw!", True, (255, 255, 255))
text_draw_coord = text_draw.get_rect()
text_draw_coord.center = (width//2, height//2)


pc_red = []
pc_yellow = []
window_bool = True
turn = 'red'
row_1 = None
score_add = True
full = 0

while window_bool:

    for event in pygame.event.get():
        print(event)
        for row in grid:  # prints grid
            print(*row)
        if event.type == pygame.QUIT:
            window_bool = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                window_bool = False

            if event.key == pygame.K_LEFT:
                selected_col = max(0, selected_col-1)
            elif event.key == pygame.K_RIGHT:
                selected_col = min(6, selected_col+1)


            if turn == 'red':
                row_1 = get_row(selected_col, grid)
                if row_1 is not None:
                    if event.key == pygame.K_RETURN:
                        grid[row_1][selected_col].append("*")

                        x_pos = COLUMN_X_POSITIONS[selected_col]
                        y_pos = ROW_Y_POSITIONS[row_1]

                        pc_red.append((x_pos, y_pos))

                        turn = 'yellow'

            elif turn == 'yellow':
                row_1 = get_row(selected_col, grid)
                if row_1 is not None:
                    if event.key == pygame.K_RETURN:
                        grid[row_1][selected_col].append("O")

                        x_pos = COLUMN_X_POSITIONS[selected_col]
                        y_pos = ROW_Y_POSITIONS[row_1]

                        pc_yellow.append((x_pos, y_pos))
                        turn = 'red'

            if (turn == 'red' or turn == 'yellow') and event.key == pygame.K_BACKSPACE:
                clear_grid(grid)
                pc_red.clear()
                pc_yellow.clear()
                turn = 'red'
                score_add = True
                full = 0

            elif turn == 'None' and event.key == pygame.K_RETURN:
                clear_grid(grid)
                pc_red.clear()
                pc_yellow.clear()
                turn = 'red'
                score_add = True
                full = 0


    col_coord = COLUMN_X_POSITIONS[selected_col]
    window.fill((0, 0, 0))

    if is_full(grid):
        window.blit(score_red, score_red_coord)
        window.blit(score_yellow, score_yellow_coord)
        window.blit(text_draw, text_draw_coord)
        turn = 'None'

    elif not check_row_yel(grid) and not check_col_yel(grid) and not check_col_red(grid) and not check_row_red(grid) and not check_x_left_red(grid) and not check_x_right_red(grid) and not check_x_left_yellow(grid) and not check_x_right_yellow(grid):
        for t in pc_red:
            window.blit(circle_red, t)
        for t_yellow in pc_yellow:
            window.blit(circle_yellow, t_yellow)

        if turn == 'red':
            window.blit(circle_red, (col_coord,40))
        elif turn == 'yellow':
            window.blit(circle_yellow, (col_coord,40))

        window.blit(board_1, board_1_coord)

    elif check_col_red(grid) or check_row_red(grid) or check_x_right_red(grid) or check_x_left_red(grid):
        score_red = font_3.render('Red Points: {}'.format(red_point), True, (255, 255, 255))
        window.blit(score_red, score_red_coord)
        window.blit(score_yellow, score_yellow_coord)
        window.blit(text_red, text_red_coord)
        window.blit(text_again, text_again_coord)
        turn = 'None'
        if score_add:
            red_point += 1
            score_add = False

    elif check_col_yel(grid) or check_row_yel(grid) or check_x_right_yellow(grid) or check_x_left_yellow(grid):
        score_yellow = font_3.render('Yellow Points: {}'.format(yellow_point), True, (255, 255, 255))
        window.blit(text_yellow, text_yellow_coord)
        window.blit(score_red, score_red_coord)
        window.blit(score_yellow, score_yellow_coord)
        window.blit(text_again, text_again_coord)
        turn = 'None'
        if score_add:
            yellow_point += 1
            score_add = False

    pygame.display.update()
    clock.tick(FPS)

pygame.quit()