"""
Pattern Observer - Système d'événements et notifications
"""

class Subject:
    def __init__(self):
        self.observers = []
    def attach(self, observer):
        self.observers.append(observer)
    def detach(self, observer):
        self.observers.remove(observer)
    def notify(self, event):
        for observer in self.observers:
            observer.update(event)

class Observer:
    def update(self, event):
        pass

# Utilisation :
# subject = Subject()
# observer = Observer()
# subject.attach(observer)
# subject.notify('event')
