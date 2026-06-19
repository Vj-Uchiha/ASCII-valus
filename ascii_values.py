print("The number for A is", ord('A'))    
print("The number for a is", ord('a'))    
print("The number for 0 is", ord('0'))  
print("The number for @ is", ord('@'))     
print("The character for 65 is", chr(65))      
print("The character for 97 is", chr(97))  

character = input("Enter a single character: ")

if(type(character) is str and len(character) == 1):

    print("This is a valid input")

else:

    print("Please enter exactly 1 character")

ascii_val = ord(character)

print(f"Character: {character}")

print(f"ASCII Value: {ascii_val}")


if ascii_val >= 65 and ascii_val <= 90:

    print("Type: Uppercase Letter")

elif ascii_val >= 97 and ascii_val <= 122:

    print("Type: Lowercase Letter")

elif ascii_val >= 48 and ascii_val <= 57:

    print("Type: Digit")

elif ascii_val == 32:

    print("Type: Space")

else:

    print("Type: Special Character")

