import math
#FONCTION SAISIR DU RAYON
def saisir_rayon
    r=float(input("entrer le rayon "))
    while r<0:
        print ("veuillez entrer un réel positif")
        r=float(input("entrer le rayon : "))
    return r
def perimetre (r)
    return 2*math.pi*r

#FONCTION SURFACE

def surface(r)
    return math.pi*r*r

#FONCTION AFFICHER

def afficher (r,p,s)
    print ("le rayon est: ",r )
    print ("le perimetre est:" p )
    print ("la surface est: " , s)

#FONCTION PRINCIPALE

def main()
    rayon=saisir_rayon()
    p=perimetre(rayon)
    s=surface (rayon)
    afficher(rayon,p,s)

main()

