"""
Token Class (Parent) for con_game_local.py
Child classes: NumberedToken, AluminumToken
"""

class Token():
    def __init__(self, color: str, position):
        self.color = color
        # maybe add image path
        self.position = position # [x, y]

        # back_to_bag() method?


class NumberedToken(Token):
    def __init__(self, color: str, position, number: int):
        super().__init__(color, position)
        self.number = number

    # try move token method
    def move_token():
        pass


class AluminumToken(Token):
    def __init__(self, color: str, position):
        super().__init__(color, position)