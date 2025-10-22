import random


word_list = [
    "about","other","which","their","there","first","could","would","these","click",
    "sound","place","great","small","after","under","still","every","thing","where",
    "think","never","heart","world","state","light","night","march","party","watch",
    "young","smile","learn","bread","laugh","chase","crisp","flame","pearl","charm",
    "grace","grape","frost","drift","bloom","maple","gleam","trace","pulse","amber",
    "creek","swirl","thorn","glint","shade","spark","vivid","misty","sharp","flair",
    "slick","gloom","flush","tempo","quick","beach","metal","happy","paint","tough",
    "blush","honor","scent","stone","crane","pride","slope","field","flute","vocal",
    "grind","spend","habit","candy","flask","drain","draft","spice","fable","solid",
    "chart","cabin","eager","flood","ridge","swing","liver","tiger","noble","petal",
    "harsh","sword","rider","smoke","trace"]


def fb(guess, answer):
    feedback = ['⬜'] * 5 
    answer = list(answer)
    guess = list(guess)

    for i in range(5):
        if target[i]==guess[i]:
            feedback[i]=None
            guess[i]=None
            
    for i in range(5):
        if guess[i]!=None and guess[i] in answer:
            feedback[i]=['🟨']
            answer[answer.index(guess[i])]=None
            
    return fb



def play():
    target= random.choice(word_list)
    
    attempts = 6       
        for attempt in range(1, attempts + 1):
            print(f"시도 {attempt}/{attempts}")
        
            while True:
                guess = input("단어 입력: ").upper().strip()
            
        