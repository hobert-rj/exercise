from validInput import inputBool, inputLetter
from mangeConsole import clearConsole
from random import choice
logo = ["""
 _   _                      ___  ___              
| | | |                     |  \/  |              
| |_| |  __ _  _ __    __ _ | .  . |  __ _  _ __  
|  _  | / _` || '_ \  / _` || |\/| | / _` || '_ \ 
| | | || (_| || | | || (_| || |  | || (_| || | | |
\_| |_/ \__,_||_| |_| \__, |\_|  |_/ \__,_||_| |_|
                       __/ |                      
                      |___/                       
""", """
     )                                 
  ( /(                                 
  )\())       (    (  (                
 ((_)\  (    ))\   )\))(    (    (     
__ ((_) )\  /((_) ((_)()\   )\   )\ )  
\ \ / /((_)(_))(  _(()((_) ((_) _(_/(  
 \ V // _ \| || | \ V  V // _ \| ' \)) 
  |_| \___/ \_,_|  \_/\_/ \___/|_||_|  
                                       
"""]
img = [""" ___________.._______
| .__________))______|
| | / /      ||
| |/ /       ||
| | /        ||.-''.
| |/         |/  _  \\
| |          ||  `/,|
| |          (\\\\`_.'
| |         .-`--'.
| |        /Y . . Y\\
| |       // |   | \\\\
| |      //  | . |  \\\\
| |     ')   |   |   (`
| |          ||'||
| |          || ||
| |          || ||
| |          || ||
| |         / | | \\
\"\"\"\"\"\"\"\"\"\"|_`-' `-' |\"\"\"|
|\"|\"\"\"\"\"\"\"\\ \\       '\"|\"|
| |        \\ \\        | |
: :         \\ \\       : : 
. .          `'       . .""",
       """ ___________.._______
| .__________))______|
| | / /      ||
| |/ /       ||
| | /        ||.-''.
| |/         |/  _  \\
| |          ||  `/,|
| |          (\\\\`_.'
| |         .-`--'.
| |        /Y . . Y\\
| |       // |   | \\\\
| |      //  | . |  \\\\
| |     ')   |   |   (`
| |          ||'||
| |          || ||
| |          || ||
| |          || ||
| |         / | | \\
\"\\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"|
|\"|\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"|\"|
| |                   | |
: :                   : : 
. .                   . .""",
       """ ___________.._______
| .__________))______|
| | / /      ||
| |/ /       ||
| | /          .-''.
| |/          /  _  \\
| |           |  `/,|
| |           \\\\`_.'
| |         .-|  |.
| |        /Y . . Y\\
| |       // |   | \\\\
| |      //  | . |  \\\\
| |     ')   |   |   (`
| |          ||'||
| |          || ||
| |          || ||
| |          || ||
| |         / | | \\
\"\\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"|
|\"|\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"|\"|
| |                   | |
: :                   : : 
. .                   . .""",
       """ ___________.._______
| .__________))______|
| |
| |
| |            .-''.
| |           /  _  \\
| |           |  `/,|
| |           \\\\`_.'
| |         .-|  |.
| |        /Y . . Y\\
| |       // |   | \\\\
| |      //  | . |  \\\\
| |     ')   |   |   (`
| |          ||'||
| |          || ||
| |          || ||
| |          || ||
| |         / | | \\
\"\\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"|
|\"|\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"|\"|
| |                   | |
: :                   : : 
. .                   . .""",
       """ __
| .|
| |
| |
| |            .-''.
| |           /  _  \\
| |           |  `/,|
| |           \\\\`_.'
| |         .-|  |.
| |        /Y . . Y\\
| |       // |   | \\\\
| |      //  | . |  \\\\
| |     ')   |   |   (`
| |          ||'||
| |          || ||
| |          || ||
| |          || ||
| |         / | | \\
\"\\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"|
|\"|\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"|\"|
| |                   | |
: :                   : : 
. .                   . .""",
       """ __
| .|
| |
| |
| |      .-''.
| |     /  _  \\
| |     |  `/,|
| |     \\\\`_.'
| |    .-|  |.
| |   /Y . . Y\\
| |  // |   | \\\\
| | //  | . |  \\\\
| |')   |   |   (`
| |     ||'||
| |     || ||
| |     || ||
| |     || ||
| |    / | | \\
\"\\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"|
|\"|\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"|\"|
| |                   | |
: :                   : : 
. .                   . .""",
       """ 



         .-''.
        /  _  \\
        |  `/,|
        \\\\`_.'
       .-|  |.
      /Y . . Y\\
     // |   | \\\\
    //  | . |  \\\\
   ')   |   |   (`
        ||'||
        || ||
        || ||
        || ||
       / | | \\
\"\\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"|
|\"|\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"\"|\"|
| |                   | |
: :                   : : 
. .                   . .""",
       """ 



         .-''.
        /  _  \\
        |  `/,|
        \\\\`_.'
       .-|  |.
      /Y . . Y\\
     // |   | \\\\
    //  | . |  \\\\
   ')   |   |   (`
        ||'||
        || ||
        || ||
        || ||
       / | | \\
 



"""]
words = ['cat', 'sun', 'cup', 'ghost', 'flower', 'pie', 'cow', 'banana', 'snowflake', 'bug', 'book', 'jar', 'snake', 'light', 'tree', 'lips', 'apple', 'slide', 'socks', 'smile', 'swing', 'coat', 'shoe', 'water', 'heart', 'hat', 'ocean', 'kite', 'dog', 'mouth', 'milk', 'duck', 'eyes', 'skateboard', 'bird', 'boy', 'apple', 'person', 'girl', 'mouse', 'ball', 'house', 'star', 'nose', 'bed', 'whale', 'jacket', 'shirt', 'hippo', 'beach', 'egg', 'face', 'cookie', 'cheese', 'ice', 'cream', 'cone', 'drum', 'circle', 'spoon', 'worm', 'spider', 'web', 'bridge', 'bone',
         'grapes', 'bell', 'jellyfish', 'bunny', 'truck', 'grass', 'door', 'monkey', 'spider', 'bread', 'ears', 'bowl', 'bracelet', 'alligator', 'bat', 'clock', 'lollipop', 'moon', 'doll', 'orange', 'ear', 'basketball', 'bike', 'airplane', 'pen', 'inchworm', 'seashell', 'rocket', 'cloud', 'bear', 'corn', 'chicken', 'purse', 'glasses', 'blocks', 'carrot', 'turtle', 'pencil', 'horse', 'dinosaur', 'head', 'lamp', 'snowman', 'ant', 'giraffe', 'cupcake', 'chair', 'leaf', 'bunk', 'bed', 'snail', 'baby', 'balloon', 'bus', 'cherry', 'crab', 'football', 'branch', 'robot']
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
            'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']


def Field(hide: str, reveal: str):
    result = ''
    for el in hide:
        if el in alphabet and not el in reveal:
            result += '_'
        else:
            result += el
    return result


clearConsole()
print(logo[0])
while inputBool("\n\nDo you want to play?", 'play', 'exit'):
    answer = choice(words)
    field = ''
    to_user = ''
    chance = len(img)-1
    while 1:
        clearConsole()
        field = Field(answer, field)
        print(
            f"{img[chance]}\n\nremaining chances: {chance}\nword: {field}\n{to_user}")
        if field == answer:
            to_user = f"{logo[1]}\n\nCongradulations, you saved the man!!!"
            break
        elif chance < 1:
            to_user = f"{img[0]}\n\nYou failed to save the man!!!\nThe answer was \"{answer}\"."
            break
        user_answer = inputLetter("Your Guess:\nEnter a letter... ")
        if user_answer in field:
            to_user = f"You have already guessed letter {user_answer}"
        elif user_answer in answer:
            to_user = "Well done, you\'re getting closer to the answer"
            field += user_answer
        else:
            to_user = "Wrong, the man is getting closer to death"
            chance -= 1
    clearConsole()
    print(to_user)
