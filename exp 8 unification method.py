facts = [
    ("parent", "Divy", "Riya"),
    ("parent", "Divy", "Amit"),
    ("parent", "Riya", "Neha"),
    ("parent", "Aman", "Karan"),

    ("male", "Divy"),
    ("male", "Aman"),
    ("male", "Karan"),

    ("female", "Riya"),
    ("female", "Neha")
]

def unify(a, b):
    if a == b:
        return True
    if a.isupper() or b.isupper():
        return True
    return False

def match(query):
    for fact in facts:
        if len(query) == len(fact):
            ok = True
            for i in range(len(query)):
                if not unify(query[i], fact[i]):
                    ok = False
                    break
            if ok:
                return True
    return False

def is_father(x, y):
    return match(("parent", x, y)) and match(("male", x))

def is_mother(x, y):
    return match(("parent", x, y)) and match(("female", x))

def is_grandparent(x, y):
    for f in facts:
        if f[0] == "parent" and f[1] == x:
            mid = f[2]
            if match(("parent", mid, y)):
                return True
    return False

def is_sibling(x, y):
    for f1 in facts:
        for f2 in facts:
            if f1[0] == "parent" and f2[0] == "parent":
                if f1[1] == f2[1] and f1[2] != f2[2]:
                    if f1[2] == x and f2[2] == y:
                        return True
    return False

x = input("Enter first person: ")
y = input("Enter second person: ")

if is_father(x, y):
    print(f"{x} is the father of {y}")
elif is_mother(x, y):
    print(f"{x} is the mother of {y}")
elif match(("parent", x, y)):
    print(f"{x} is the parent of {y}")
elif is_grandparent(x, y):
    print(f"{x} is the grandparent of {y}")
elif is_sibling(x, y):
    print(f"{x} is the sibling of {y}")
else:
    print("No relation found")




facts = [

    ("parent", "Dev", "Riya"),
    ("parent", "Dev", "Amit"),
    ("parent", "Riya", "Neha"),
    ("parent", "Aman", "Karan"),
    ("parent", "Aman", "Sara"),
    ("parent", "Neha", "Ira"),
    ("parent", "Karan", "Vivaan"),


    ("male", "Dev"),
    ("male", "Aman"),
    ("male", "Karan"),
    ("male", "Amit"),
    ("male", "Vivaan"),
    ("female", "Riya"),
    ("female", "Neha"),
    ("female", "Sara"),
    ("female", "Ira"),
    
    ("sibling", "Riya", "Amit"),   
    ("sibling", "Karan", "Sara"), 
    ("grandparent", "Dev", "Neha"),  
    ("grandparent", "Dev", "Ira")    
]





facts = [
    ("parent", "Kabir", "Myra"),
    ("parent", "Kabir", "Ishan"),
    ("parent", "Myra", "Zaina"),
    ("parent", "Rohit", "Arjun"),
    ("parent", "Rohit", "Liva"),
    ("parent", "Zaina", "Orin"),
    ("parent", "Arjun", "Tara"),
    
    ("male", "Kabir"),
    ("male", "Rohit"),
    ("male", "Arjun"),
    ("male", "Ishan"),
    ("male", "Orin"),

    ("female", "Myra"),
    ("female", "Zaina"),
    ("female", "Liva"),
    ("female", "Tara"),

    ("sibling", "Myra", "Ishan"),
    ("sibling", "Arjun", "Liva"),
    ("grandparent", "Kabir", "Zaina"),
    ("grandparent", "Kabir", "Orin")
]