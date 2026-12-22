"""This program translates English text to Morse code and vice versa.
Rules for conversion to morse code:
1. short gap (between letters): single space ' '
5. medium gap (between words): double space '  '
"""

# Dictionary representing the morse code chart
MORSE_CODE_DICT = { 'A':'.-', 'B':'-...',
                    'C':'-.-.', 'D':'-..', 'E':'.',
                    'F':'..-.', 'G':'--.', 'H':'....',
                    'I':'..', 'J':'.---', 'K':'-.-',
                    'L':'.-..', 'M':'--', 'N':'-.',
                    'O':'---', 'P':'.--.', 'Q':'--.-',
                    'R':'.-.', 'S':'...', 'T':'-',
                    'U':'..-', 'V':'...-', 'W':'.--',
                    'X':'-..-', 'Y':'-.--', 'Z':'--..',
                    '1':'.----', '2':'..---', '3':'...--',
                    '4':'....-', '5':'.....', '6':'-....',
                    '7':'--...', '8':'---..', '9':'----.',
                    '0':'-----', ', ':'--..--', '.':'.-.-.-',
                    '?':'..--..', '/':'-..-.', '-':'-....-',
                    '(':'-.--.', ')':'-.--.-'}

#reverse dictionary to decode morse code back to English
REVERSE_MORSE_CODE_DICT = {value: key for key, value in MORSE_CODE_DICT.items()}


def encrypt_to_morse_code(message):
    """Function to encrypt the string according to the morse code chart"""
    cipher = ''
    for letter in message:
        if letter != ' ':
            # Looks up the dictionary and adds the corresponding morse code
            try:
                cipher += MORSE_CODE_DICT[letter] + ' '
            except KeyError:
                # Handle characters not in the dictionary
                print(f"Character '{letter}' cannot be converted to Morse code.")
                cipher += ' '
        else:
            # 1 space indicates different characters and 2 indicates different words
            cipher += ' '
    return cipher

def decrypt_from_morse_code(message):
    """Function to decrypt the morse code to English"""
    message += '  '  # Adding extra space to handle the last word
    sentence = ''
    wordie = ''
    alphabet = ''
    cichar = ''
    citext = ''
    previous_char = ''
    for cichar in message:
        if (cichar == ' ' and previous_char == ' '):  # checks for new word (double space)
            sentence += wordie + ' '
            wordie = ''
            alphabet = ''
            citext = ''
        else:
            if cichar == ' ':  # checks for new character (single space)
                alphabet += REVERSE_MORSE_CODE_DICT.get(citext, '')
                #print(f"Decrypted character: {alphabet}")
                wordie += alphabet
                citext = ''
                alphabet = ''

            else:
                citext += cichar
        
        previous_char = cichar        

    return sentence

choice =   input("Enter '1' to convert English to Morse code or '2' to convert Morse code to English: ")

if choice == '1':
    message = input("Enter the English message to convert to Morse code: ")
    print(encrypt_to_morse_code(message.upper()))
elif choice == '2':
    message = input("Enter the Morse code message to convert to English: ")
    print(decrypt_from_morse_code(message))
else:
    print("Invalid choice. Please enter '1' or '2'.")