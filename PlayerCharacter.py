class PlayerCharacter:
    def __init__(self, name='No name declared'):
        self.name = name

    def run(self):
        print('running now')

player1 = PlayerCharacter('Anna')
print (player1.name)

player1.name = 'Tom'
player1.run()
print (player1.name)

player2 = PlayerCharacter()
print (player2.name)