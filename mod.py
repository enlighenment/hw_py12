import random as rnd



def valid_word(word):
    word = word.strip().lower()
    
    if len(word) != 1:
        return False, "введите 1 букву"
    
    if not word.isalpha():
        return False, "только буквы алфавита"
    
    return True, word



def check_symb(symb, word, trust_symb):
    if symb in trust_symb:
        return False 
    
    if symb in word:
        trust_symb.add(symb)
        return True
    
    return False



def repl(word, trust_symb):
    return " ".join(char if char in trust_symb else "_" for char in word)



def start():
    words = ["буква", "слово", "строка", "абзац"]
    secret_word = rnd.choice(words)
    trust_symb = set()
    max_attempts = 6
    attempts = max_attempts
    
    print(f"слово: {repl(secret_word, trust_symb)}\nосталось {attempts} попыток")
    
    while attempts > 0:
        symb = input("\nвведите букву: ")
        
        
        is_valid, result = valid_word(symb)
        if not is_valid:
            print(f"ошибка, {result}")
            continue
        
        symb = result
        
        
        if check_symb(symb, secret_word, trust_symb):
            print(f"буква '{symb}' есть в слове")
        else:
            attempts -= 1
            print(f"такой буквы нет\n oсталось попыток: {attempts}\n")
        
        
        chrtchk = repl(secret_word, trust_symb)
        print(f"слово: {chrtchk}")
        
        
        if "_" not in chrtchk:
            print("\nвы угадали слово!")
            return
    

    
    print(f"\nвы проиграли")
    print(f"загаданное слово: '{secret_word}'")