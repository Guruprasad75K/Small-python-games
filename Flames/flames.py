def main():  
    print()
    name1 = input("Enter player 1 name: ")
    name2 = input("Enter player 2 name: ")
    count = compare(name1,name2)
    print(f"Relationship status: {rel(count)}")

def compare(name1,name2):
    Name1 = list(name1)
    Name2 = list(name2)
    len1 = len(Name1)
    len2 = len(Name2)
    maxCount = len1 if len1 >= len2 else len2
   
    for i in range(len1):
        for j in range(len2):
           
            if Name1[i] == Name2[j]:
                Name1[i] = " "
                Name2[j] = " "
               
    count = 0
    for i in range(len1):
        if Name1[i] ==" ":
            continue
        count += 1
       
    for i in range(len2):
        if Name2[i] ==" ":
            continue
        count += 1
       
    return count
   
def rel(count):
    flames = ['Friends', 'Lovers', 'Affectionate', 'Marriage', 'Enemies', 'Sibling']
    return flames[(count % 6)-1]
   
main()
