class GameCharacter:
    def __init__(self,name='',health=100,mana=50,level=1):

        self._name = name
        self._health = health
        self._mana = mana
        self._level = level

    @property
    def name(self):
        return self._name
    @property
    def health(self):
        return self._health
    @health.setter
    def health(self, value):
        if value <0:
            self.health =0
        if value >100:
            self.health =100
        return self.health
    @property
    def mana(self):
        return self.mana
    @mana.setter
    def mana(self,value):
        if value<0:
            self.mana=0
        if value >50:
            self.mana=50
        return self.mana
    @property
    def level(self):
        return self.level
    def level_up(self):
        self._level +=1
        






    
