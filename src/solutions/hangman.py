import random
game_words = ["python"]
word = random.choice(game_words)

print("Welcome to Hangman!")
placeholder = "_" * len(word)
print(placeholder)


user_attempts = len(word)

temp_word = ""
while user_attempts > 0:
    user_guesses = input("Enter a letter: ")
    
        
    
    for i in word:

        if user_guesses == i:
            temp_word += user_guesses
            break
        else:
            temp_word += "_"
    print(temp_word)
    user_attempts -= 1
    