"""
Pattern Composite - Gestion des éléments du niveau
"""

class GameComponent:
    def render(self):
        pass

class Block(GameComponent):
    def render(self):
        # ...affiche un bloc...
        pass

class Enemy(GameComponent):
    def render(self):
        # ...affiche un ennemi...
        pass

class Level(GameComponent):
    def __init__(self):
        self.children = []
    def add(self, component):
        self.children.append(component)
    def render(self):
        for child in self.children:
            child.render()

# Utilisation :
# level = Level()
# level.add(Block())
# level.add(Enemy())
# level.render()
