import inspect
import random
import re
import logging
import time




class Ship:
    """
    атрибуты
        long - длина корабля
        direction - направление (горизонтальное или вертикальное)
        row_ - номер строки начала корабля
        col_ - номер столбца начала корабля
        life_ - количество оставшихся жизней
    методы
        find_free_place_new2 - поиск координаты размещения начала корабля


    """

    def __init__(self, long, direction = None, row_ = None, col_= None, life_ = None):
        self.long = long # длина корабля
        self.direction = direction # направление корабля, H - горизонт, V - вертик.
        self.row_ = row_ # начальная координата (строка)
        self.col_ = col_ # начальная координата (столбец)
        self.life_ = life_
        logging.info(f" Создаем ship {self.long}, {self.direction}, {self.row_}, {self.col_}")



    def find_free_place_new2(self, dots_list, size_map, board_):
        # dots_list - текущее состояние точек поля
        """ случайно выбирается тип размещения, H - горизонтальный или V - вертикальный
            и координаты начала корабля"""
        self.direction  = random.choice(['H', 'V'])

        s = ['H', 'V'] if self.direction == 'H'  else ['V', 'H']

        dots_for_start = [] # список точек, подходящих для начала корабля
        for self.direction in s: #
            #logging.info(f" длина корабля {self.long}, направление {self.direction} ")

            for i in range(size_map - self.long):
                for j in range(size_map) :
                    row_ = j if self.direction == 'H' else i
                    col_ = i if self.direction == 'H' else j

                    #logging.info(f"Проверяем ({row_}, {col_}) - начало корабля {self.long} - {self.direction} ")
                    res = board_.check_line_dots(row_, col_, self.direction, self.long, dots_list)
                    if res:
                        #logging.info(f"({row_}, {col_}) - подходит для {self.long} - {self.direction}")
                        dots_for_start.append((row_,col_))

            if dots_for_start:  # если найдена есть хоть одна подходящая точка для начала корабля
                break # выходим из цикла. Иначе пробуем другое направление корабля


        #logging.info (f" количество возможных точек для корабля {len(dots_for_start)}")
        if dots_for_start: # если есть хоть одна подходящая точка для начала корабля
            random_dot_start = random.choice(dots_for_start)

            self.row_ = random_dot_start[0]
            self.col_ = random_dot_start[1]
            #logging.info (f" Контроль001 Выбрана точка (x,y) = ({self.row_},{self.col_ }) - {self.long} - {self.direction}")
            return True, self.row_,  self.col_ , self.direction
        else:
            return False, False, False, False


