user_string = input("enter some text")
word = input("enter a word")
print(user_string.find(word))
if user_string.find(word) == -1:
    print("the word",word,"was not in the",user_string.find(word))