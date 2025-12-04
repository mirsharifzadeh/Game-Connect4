ROWS = 6
COLS = 7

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

def drop_disc_red(col, grd):

    row1 = 5
    while grd[row1][col]:

        row1 -= 1
        if row1 == -1:
            return True

    else:

        grd[row1][col].append('*')

    return None

def drop_disc_yellow(col, grd):

    row1 = 5
    while grd[row1][col]:

        row1 -= 1
        if row1 == -1:
            return True

    else:

        grd[row1][col].append('O')

    return None

def check_row(grd):

    for i in range(0, 6):

        for j in range(0, 4):

            if grd[i][j:j+4] == [['*'], ['*'], ['*'], ['*']]:

                print("Red Wins!")
                return True

            elif grd[i][j:j + 4] == [['O'], ['O'], ['O'], ['O']]:

                print("Yellow Wins!")
                return True

    return None

def check_col(grd):

    for j in range(0, 7):
        red = 0
        yel = 0
        for i in range(0, 6):

            if grd[i][j] == ['*']:

                red += 1
                if red == 4:

                    print("Red Wins!")
                    return True


            else:

                red = 0

            if grd[i][j] == ['O']:

                yel += 1
                if yel == 4:

                    print("Yellow Wins!")
                    return True

            else:
                yel = 0

    return None

def check_x_right_red(grd):

    for i in range(3, 6):
        m = 0
        for j in range(0, 4):
            for k in range(0, 4):
                if grd[i-k][j+k] == ['*']:
                    m += 1

                if m == 4:
                    return True

    return None

def check_x_right_yellow(grd):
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
    for i in range(3, 6):
        for j in range(0, 4):
            m = 0
            for k in range(6, 3, -1):
                if grd[i - k][j - k] == ['*']:
                    m += 1

                if m == 4:
                    return True

    return None

def check_x_left_yellow(grd):
    for i in range(3, 6):
        for j in range(0, 4):
            m = 0
            for k in range(6, 3, -1):
                if grd[i - k][j - k] == ['O']:
                    m += 1

                if m == 4:
                    return True

    return None


grid = [[[] for _ in range(COLS)] for _ in range(ROWS)]


while check_col(grid) is None and check_row(grid) is None and check_x_left_red(grid) is None and check_x_right_red(grid) is None and check_x_left_yellow(grid) is None and check_x_right_yellow(grid) is None:

    for row in grid: #prints grid
        print(*row)

    column = int(input("Red - Enter Column: "))
    while column not in range(1, 8):
        column = int(input("Enter valid column (1~7) --- "))
    while drop_disc_red(column-1, grid):
        column = int(input("Column {} is full, select another --- ".format(column)))

    if check_col(grid) or check_row(grid) or check_x_left_yellow(grid) or check_x_right_yellow(grid) or check_x_right_red(grid) or check_x_left_red(grid):
        break

    for row in grid:  # prints grid
        print(*row)

    column = int(input("Yellow - Enter Column: "))
    while column not in range(1, 8):
        column = int(input("Enter valid column (1~7) --- "))
    while drop_disc_yellow(column-1, grid):
        column = int(input("Column {} is full, select another --- ".format(column)))