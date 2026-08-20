#Write a program to fill in a letter template given below with name and date

a = '''Dear <Name>
         You are selected!
           <Date>'''

print(a.replace("<Name>" , "nimra") .replace("<Date>" , "20 Aug 2026"))