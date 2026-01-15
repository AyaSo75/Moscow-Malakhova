import arcade
import random

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "The Last Door"


# возможные состояния игры
class GameState:
    MENU = "menu"
    STORY = "story"
    LEVEL = "level"
    ENDING = "ending"


# управление игрой
class GameApp(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        arcade.set_background_color(arcade.color.DARK_IMPERIAL_BLUE)

        self.game_state = GameState.MENU
        self.story_manager = StoryManager()
        self.current_level = None
        self.player = None
        self.wall_list = None

    def setup(self):
        pass

    def on_draw(self):
        self.clear()

    def on_update(self, delta_time):
        pass

    def on_key_press(self, key, modifiers):
        pass


# в этом классе будут реализована работа с сюжетом игры
class StoryManager:
    def __init__(self):
        pass

    def get_current_scene(self):  # получить номер текущей сцены
        pass

    def make_choice(self, choice_index):  # сделать и сохранить выбор
        pass

    def is_ending(self):  # выбор концовки на основе выбора
        pass

    def get_ending_type(self):  # получить тип нужной концовки
        pass


# создание уровней, будет реализовано с помощью библиотеки random
class Level:
    def __init__(self, level_number):
        pass

    def get_entry(self):  # выбор входа в лабиринт
        pass

    def get_exit(self):  # выбор выхода
        pass

    def generate_path(self):  # генерация пути для каждого лабиринта
        pass

    def generate_maze(self):  # генерация лабиринта
        pass


# класс игрока
class Player(arcade.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.center_x = x
        self.center_y = y
        self.speed = 5

    def move(self, dx, dy):  # движение персонажа
        self.center_x += dx * self.speed
        self.center_y += dy * self.speed

    def get_position(self):  # получить координаты положения героя в пространстве
        pass

    def set_position(self, x, y):  # изменить позицию героя
        pass


# запуск игры
def main():
    window = GameApp()
    arcade.run()


if __name__ == "__main__":
    main()