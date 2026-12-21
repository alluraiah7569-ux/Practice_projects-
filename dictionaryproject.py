'''Dictionary of words
Create a program that manages a dictionary of word meanings. The program
should allow users to perform the following actions:
Ensure the program handles invalid inputs gracefully. Use a while loop to keep the
program running until the user chooses to exit.'''


dictionary = {}
while True:
    choice = input('''
    1. Add a word.
    2. Search for meaning.
    3. Display All words.
    4. Update meaning.
    5. Delete word.
    6. Exit.
    
    please enter one of your choice:  ''')

    if choice == "1":
        word = input("Enter the word: ").lower()
        meaning = input("Enter the meaning: ").lower()
        dictionary[word]= meaning
        print(f"The {word} : {meaning} added to the dictionary")
    elif choice =="2":
        word = input("Enter the word you want know the meaning for :").lower
        if word in dictionary:
            print(f"Meaning for {word} is", dictionary [word])    
        else:
            print("word dosnt exit in dictionary")
    elif choice == "3":
        for k, v in dictionary.items():
            print(f"{k} : {v} ")
    elif choice == "4":
        word = input("Enter the meaning for which the meaning to be updated:").lower()
        meaning = input("Enter the meaning to be updated:  ").lower()
        if word in dictionary:
            dictionary[word] = meaning
            print(f"Updated the dictionary with {word} : {meaning}")
        else:
            print(f"Entered {word} does not exist")
    elif choice =="5":
        word = input("Enter the word to be removed:  ").lower()
        if word in dictionary:
            dictionary.pop(word)
            print(f"Remove the item related to {word} from dictionary",dictionary)
        else:
            print(f"Entered {word} does not exist")
    elif choice == "6":
        print("Existing programe....")
        break        