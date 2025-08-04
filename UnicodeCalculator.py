ALPHABET = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']

# Repeats forever
while True:
    word = input('what is your word?: ')
    amount=0
    # A loop for each letter in the word
    for letters in word:
        # A loop 26 times to match the letters of the word to the alphabet
        for count in range(0,26):
            # Uppercase alphabet match
            if(ALPHABET[count])==(letters):
                amount+=count+65
            # Lowercase alphabet match
            if(alphabet[count])==(letters):
                amount+=count+97
    print('Your amount: '+str(amount))