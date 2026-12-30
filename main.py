import string
import random as rand


a= string.ascii_lowercase
action= input("Enter the Action you want to perform: ")
match action.title():
    case "Encode":
        encode_Message= input("Enter the Message: ")
        words= encode_Message.split()

        for word in words:

            if len(word)>=3:
                a1= rand.choices(a,k=3)
                a2=rand.choices(a,k=3)
                print(f"{''.join(a1)}{word[1:] + word[0]}{''.join(a2)}",end=" ")

            else:
                print(word[-1::-1],end=" ")

    case 'Decode':
        decode_Message= input("Enter the Message: ")
        words= decode_Message.split()

        for word in words:

            if len(word)>=3:
                print(word[-4] + word[3:(len(word)-4)])
            else:
                print(word[-1::-1])


