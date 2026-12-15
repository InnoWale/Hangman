
import random
from english_words import get_english_words_set

# Get a lowercase set of English words
words = list(get_english_words_set(['web2'], lower=True))


print("This game is called HANGMAN!!")
print("A RANDOM word is chosen from the dictionary. As a player your aim is to guess the word")
print("You can win by guessing ALL the letters in the word or by guessing the word!!")
print("HAVE FUN!! :)")

Chosen_Word = words[random.randint(0,len(words)-1)].lower()

Guesses = []
MissingValue = 0
Active = True
Attempts_Left = 15

def Check_Word(word_guess,Chosen_Word,Guesses): 
    global Active
    global Attempts_Left

    # checks if the player guess matches the chosen word
    if word_guess == Chosen_Word.lower():
        print("YOU GUESSED THE CORRECT WORD!!")
        print("You gueesed the word in ", str(15 - Attempts_Left), " Attempt")
        if input("If you would like to play again type 'yes'").lower() == "yes":
            Active = True
            Guesses.clear()
            return True
        else:
            Active = False
            Guesses.clear()
            print("Thanks for playing")
            return False
    else:

        if word_guess in Guesses:
            print("You've guessed this already")
            return False
        else:
            Guesses.append(word_guess)
            Attempts_Left -= 1
            
        # checks if the player can continue playing
        if Attempts_Left <= 0:
            print("You failed to guess the word within the given number of attempt")
            print("The word was ", Chosen_Word.upper())
            if input("If you would like to play again type 'yes '").lower() == "yes":
                Active = True
                Attempts_Left = 15
                Guesses.clear()
                return True
            else:
                Active = False
                Guesses.clear()
                print("Thanks for playing")
                return False
        else:
            print("Not quite")
            print("Attempts left: ",str(Attempts_Left))
        return False

def Check_Char(char_guess,Chosen_Word,MissingValue,Guesses):
    global Active
    global Attempts_Left

    # checks if the player guess is in the chosen word

    if char_guess in Guesses:
        print("You have guessed this. Try something else")
        return False
    
    elif char_guess in Chosen_Word:
        Guesses.append(char_guess)

        # Prints the chosen word which only shows the correct character guessed
        for x in Chosen_Word:
            if x in Guesses:
                print(" " + x.capitalize(), end = "")
            else:
                print(" X", end = "")
                MissingValue += 1
    
        if MissingValue == 0:
            print("")
            print("Congrats you won")
            print("You gueesed the word in ", str(15 - Attempts_Left).capitalize, " Attempt")

            if input("If you would like to play again type 'yes'").lower() == "yes":
                Active = True
                Guesses.clear()
                return True
            else:
                Active = False
                Guesses.clear()
                print("Thanks for playing")
                return False

        else:
            print("")
            print("Nice")
            print("Attempts left: ",str(Attempts_Left))
            MissingValue = 0
            return False
        
    else:
        # checks if the player can continue playing
        if Attempts_Left <= 0:
            print("You failed to guess the word within the given number of attempt")
            print("The word was ", Chosen_Word.upper())
            if input("If you would like to play again type 'yes'").lower() == "yes":
                Active = True
                Attempts_Left = 15
                Guesses.clear()
                return True
            else:
                Active = False
                Guesses.clear()
                print("Thanks for playing")
                return False
        else:
            Guesses.append(char_guess)
            Attempts_Left -= 1
            print("Not quite")
            print("Attempts left: ",str(Attempts_Left))
            return False

while Active:
    Input = input().lower()

    # Prevent number guesses
    try:
        int(Input) + 1
    except ValueError:
        pass
    else:
        print("No integers allowed :)")
        continue
 
    if len(Input) > 1: #Check if the player is trying to guess a word

        if Check_Word(Input,Chosen_Word,Guesses):
            Chosen_Word = words[random.randint(0,len(words)-1)].lower()

    elif len(Input) == 1: 
       if  Check_Char(Input,Chosen_Word,MissingValue,Guesses):
            Chosen_Word = words[random.randint(0,len(words)-1)].lower()

    else:
        print("You must input a value") 
        pass
