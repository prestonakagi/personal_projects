"""
Token Class (Parent) for con_game_local.py
Child classes: NumberedToken, AluminumToken
"""

class Token():
    def __init__(self, color: str, name: str, position):
        self.color = color
        self.name = name
        # maybe add image path
        self.position = position # [row, column]

        # back_to_bag() method?


class NumberedToken(Token):
    def __init__(self, color: str, name: str, position, number: int):
        super().__init__(color, name, position)
        self.number = number

    # try move token method
    def move_token():
        pass


class AluminumToken(Token):
    def __init__(self, color: str, name: str, position):
        super().__init__(color, name, position)