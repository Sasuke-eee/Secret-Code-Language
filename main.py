import string
import random as rand



def Encoding(message):
    word_list= message.split()
    
    for word in word_list:
    
        if len(word)>=3:
            a1= rand.choices(a,k=3)
            a2=rand.choices(a,k=3)
            print(f"{''.join(a1)}{word[1:] + word[0]}{''.join(a2)}",end=" ")
        elif word=='.' or word==' ' or word==',':
            print(word,end=' ') 
        else:
            print(f'{word[-1::-1]}',end=" ")

def Decoding(message):
    words= message.split()

    for word in words:

        if len(word)>=3:
            print(word[-4] + word[3:(len(word)-4)],end=" ")
        else:
            print(word[-1::-1],end=" ")

a= string.ascii_lowercase
action= input("Enter the Action you want to perform(E for Encode/ D for Decode): ")
match action.title():
    case "E":
        encode_Message= input("Enter the Message: ")
        Encoding(encode_Message)

    case 'D':
        decode_Message= input("Enter the Message: ")
        Decoding(decode_Message)

    
    case _:
        print("Invalid Output")
    


