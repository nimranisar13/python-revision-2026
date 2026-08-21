# Write a program to create a dictionary of Hindi words with values as their English
# translation. Provide user with an option to look it up!

Translate_dic = {"kadu" : "pumpkin",
                 "bhindi" : "Okra",
                 "madad" : "help" ,
                 "billi" : "cat"}

word = input("enter the word you want the meaning of:")

print(Translate_dic.get(word))

#another way 
#print(Translate_dic[word])