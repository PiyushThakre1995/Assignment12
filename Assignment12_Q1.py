def isVowels(ch):
    Vowels="aeiou"
    if ch in Vowels:
        return True
    else:
        return False

def main():

    Cha=(input("Enter the character:"))
    Ret=isVowels(Cha)

    if Ret:
        print(Cha, "is Vowel")
    else:
        print(Cha, "is not Vowel")

    

if __name__ == "__main__":
    main()