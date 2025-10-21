lista = []
def escolha(txt):
    l = ""
    while True:
        p = input(l + txt)
        if p == "a" or p == "b":
            return p
        l = "A resposta é (a) ou (b) larga de ser burrinho.\n "
print("Como você gosta de você viver tranquilamente ou agitadamente ?")        
if input.button_is_pressed(Button.A):    
    p1 = "a"
else:
    p1 = "b"

print("Você prefere dia (a) ou noite (b) ?\n")
if input.button_is_pressed(Button.A):
    p2 = "a"
else:
    p2 = "b"

print("Qual você prefere cabelo curto (a) ou grande (b) ?\n")
if input.button_is_pressed(Button.A):
    p3 = "a"
else:
    p3 = "b"
print("Qual instrumento  Violão (a) ou Guitarra (b) ?\n")
if input.button_is_pressed(Button.A):
    p4 = "a"
else:
    p4 = "b"


lista.append(p1)
lista.append(p2)
lista.append(p3)
lista.append(p4)

if lista == ["a","a","a","a"]:
    print("Octopus's Garden")
elif lista == ["a","a","a","b"]:
    print("Be the one - The Fray")
elif lista == ["a","a","b","a"]:
    print("Swet home Alabama")
elif lista == ["a","a","b","b"]:
    print("Fury of the Storm")
elif lista == ["a","b","a","a"]:
    print("Life is highway")
elif lista == ["a","b","a","b"]:
    print("scream")
elif lista == ["a","b","b","a"]:
    print("Life Is Killing me")
elif lista == ["a","b","b","b"]:
    print("Clone")
elif lista == ["b","a","a","a"]:
    print("Roundabout")
elif lista == ["b","a","a","b"]:
    print("Fear of the Dark")
elif lista == ["b","a","b","a"]:
    print("Hollow")
elif lista == ["b","a","b","b"]:
    print("Everything will freeze")
elif lista == ["b","b","a","a"]:
    print("Voice of the soul ")
elif lista == ["b","b","a","b"]:
    print("The optimist - Skinless")
elif lista == ["b","b","b","a"]:
    print("Nihilus - Carcosa")
else:
    print("Hacksaw Surgery - Gutural Slug")
    
    