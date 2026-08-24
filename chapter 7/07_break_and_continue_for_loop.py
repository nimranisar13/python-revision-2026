#H



for i in range(100):
    if (i==34):
        break # exist the loop right now
    print(i) #this print from (1....33) and then it break the loop



for i in range(100):
    if(i ==34):
        continue # skip this iteration and then print (1 .....33,35,......99). only 34 is missing
    #continue says that skip the next line of code (print(i)) but continue the loop thats why 34 didnt print and it goes back to the "for loop" for further iteration
    print(i)

