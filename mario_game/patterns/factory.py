"""
Pattern Factory - Création des objets du jeu
"""

class GameObjectFactory:
    @staticmethod
    def create_object(type):
        if type == 'block':
            return Block()
        elif type == 'enemy':
            return Enemy()
        # ...autres types...
        else:
            return None


from patterns.composite import GameComponent

class Block(GameComponent):
    def render(self):
        pass

class Enemy(GameComponent):
    def render(self):
        pass

# Utilisation :
# obj = GameObjectFactory.create_object('block')
