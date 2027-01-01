"""
Token Class (Parent) for con_game_local.py
Child classes: NumberedToken, AluminumToken
"""

class Token():
    def __init__(self, color: str, position):
        self.color = color
        # maybe add image path
        self.position = position # [row, column]

        # back_to_bag() method?


class NumberedToken(Token):
    def __init__(self, color: str, name: str, position, number: int):
        super().__init__(color, position)
        self.name = name # "Token{number type}_{instance number}"
        self.number = number # type of token

    # try move token method
    def move_token():
        pass


class AluminumToken(Token):
    def __init__(self, color: str, name: str, position):
        super().__init__(color, position)
        self.name = name # "Al_{instance number}"