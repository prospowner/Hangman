if __name__ == "__main__":
    print("Welcome to hangman or word guesser!")

    word = "EVAPORATE"
    guessed = ["_"] * len(word)
    word = list(word)
    guessed = list(guessed)
    istguessed = []
    letter = input("Enter a letter: ").upper()
    while True:
        if letter.upper() in istguessed:
            print("You already guessed that letter. Try again.")
        elif letter.upper() in word:
            index = word.index(letter.upper())
            guessed[index] = letter.upper()
            word[index] = "_"
            print("Good guess!")

        else:
            print("".join(guessed))
            if letter is not "":
                istguessed.append(letter.upper())
            letter = input("Enter a letter: ").upper()
        if "_" not in guessed:
            print("Congratulations! You've guessed the word:", "".join(guessed))
            break
