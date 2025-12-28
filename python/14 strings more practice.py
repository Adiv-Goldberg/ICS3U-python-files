#1 Ask the user to input a sentence. Look for the letter “a”. If “a” is in the sentence, it should output its location, “letter a is at index 5”. Otherwise, it should output “There is no letter a”

sentence = input("enter a sentence: ")
index = str.find(sentence.lower(), "a")

if index != -1:
    print("the first a is at index", index)
else:
    print("no a")
    
#2-5

phrase = input("enter a 2 word phrase with a space in between: ")
index = str.find(phrase," ")
new_phrase = phrase[:index]
print(new_phrase)

new_phrase = phrase[index+1:]
print(new_phrase)

new_phrase = phrase[:index] + phrase[index+1:]
print(new_phrase)

#6

user_input = input("enter a number: ")

if str.isdigit(user_input):
    print(2*user_input)


