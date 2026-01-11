"""
Pattern State - Gestion des états du personnage Mario
"""

class MarioState:
    def handle_input(self, input):
        pass
    def update(self):
        pass

class SmallMario(MarioState):
    def handle_input(self, input):
        # ...gestion des entrées pour Mario petit...
        pass

class SuperMario(MarioState):
    def handle_input(self, input):
        # ...gestion des entrées pour Mario super...
        pass

# Utilisation :
# mario_state = SmallMario()
# mario_state.handle_input('jump')
