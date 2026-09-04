#. Write a python function to remove a given word from a list and strip it at the same time.


#  To remove the given word
def remove(l, word):
    l.remove(word)
    return 


l = ["ATG", "GTA", "TTC", "CTA", "AAA", "TAAA"]
remove(l, "AAA")
print(l)


# To remove and strip

def rem(l, word):
    n = []
    for item in l:
        if not(item == word):
            n.append(item.strip(word))
    return n


l = ["ATG", "GTA", "TTC", "CTA", "AAA", "TAAA"]

print(rem(l, "AAA"))