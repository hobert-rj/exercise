from random import choice, randint
from validInput import inputNum
num: int
lvl: int = 1
score: int = 0
i_pool: list[int]
rand_pool: list[int]
dvsble_pool: list[int]
uLim: int
dLim: int


def hint():
    """Gernerates hints for player"""
    global rand_pool, i_pool, dvsble_pool, num
    if i_pool == []:
        print("No hint is left.")
        return True
    i = choice(i_pool)
    if i == 1:
        h = choice(rand_pool)
        if num < h:
            print(f"It\'s smaller than {h}.")
            rand_pool = list(filter(lambda x: x < h, rand_pool))
        elif num > h:
            print(f"It\'s greater than {h}.")
            rand_pool = list(filter(lambda x: x > h, rand_pool))
        else:
            hint()
        if rand_pool == []:
            i_pool.remove(1)
    elif i == 0:
        if dvsble_pool == [0]:
            print(f"It\'s a prime number.")
            i_pool.remove(0)
        elif dvsble_pool == [] or num == 0:
            i_pool.remove(0)
            hint()
        else:
            h = choice(dvsble_pool)
            print(f"It\'s divisible by {h}.")
            dvsble_pool.remove(h)
    elif i == 2:
        i_pool.remove(2)
        if num != 0:
            l = len(str(abs(num)))
            up: int = 10**l
            dp: int = 10**(l-1)-1
            un = -dp
            dn = -up
            print(f"It has {l} digit{'' if l==1 else 's'}.")
            rand_pool = list(filter(lambda x: (x > dp and x < up)
                             or (x > dn and x < un), rand_pool))
        else:
            hint()
    elif i == 3:
        i_pool.remove(3)
        if num > 0:
            print("It\'s positive.")
            rand_pool = list(filter(lambda x: x > 0, rand_pool))
        elif num < 0:
            print("It\'s negative.")
            rand_pool = list(filter(lambda x: x < 0, rand_pool))
        else:
            print("It\'s nor negative nor positive.")


def game():
    """Handels each set of game"""
    global lvl, score, num, uLim, dLim
    iscore = 10
    while iscore > -1:
        punish = hint()
        if num == inputNum("Guess the number, press enter to check... ", downLim=dLim, upLim=uLim):
            print(
                f"*******\nWell done, you completed level {lvl}. Score: {iscore} out of 10. The number was {num}\n*******")
            score += iscore*(lvl+1)/2
            lvl += 1
            play()
            return
        elif punish:
            iscore -= 3
        else:
            iscore -= 1
    print(f"*******\nGame Over. The number was {num}\n*******")
    play('end')


def play(gamecmd: str = ''):
    """Menu and handeler of game as a whole"""
    global lvl, num, rand_pool, i_pool, dvsble_pool, score, uLim, dLim
    uLim = 10**lvl-1
    dLim = -(10**lvl)+1
    print("-------------------------------------------")
    if gamecmd == '':
        gamecmd = input(
            f'level {lvl}: number between {dLim} and {uLim}\nDo you want to play level {lvl}?\nType: "play" to play, "score" to see total score, "end" to end the game... ').lower()
    if gamecmd == "play":
        num = randint(dLim, uLim)
        rand_pool = list(range(dLim, uLim+1))
        rand_pool.remove(0)
        rand_pool.remove(-1)
        rand_pool.remove(1)
        try:
            rand_pool.remove(num)
            rand_pool.remove(-num)
        except ValueError:
            pass
        if num != 0:
            dvsble_pool = list(filter(lambda x: num %
                               x == 0 and x > 0, rand_pool))
            if dvsble_pool == []:
                dvsble_pool = [0]
        if lvl == 1:
            i_pool = [0, 1, 3]
        else:
            i_pool = [0, 1, 2, 3]
        game()
    elif gamecmd == "score":
        print(f"You\'re overal score is {score}.")
        play()
    elif gamecmd == "end":
        print(f"You\'re overal score is {score}.")
    else:
        print("Invalid input. Try again!")
        play()


play()
