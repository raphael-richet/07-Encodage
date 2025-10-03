#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne de caractères passée en argument selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    
    if not s:
        return []
    C=[s[0]]
    O=[1]
    for k in range(1,len(s)):
        if s[k]==s[k-1]:
            O[-1]+=1
        else:
            C.append(s[k])
            O.append(1)  
    return list(zip(C,O))


def artcode_r(s):
    """retourne la liste de tuples encodant une chaîne de caractères passée en argument selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    if not s:
        return []
    count=1
    while count<len(s) and s[count]==s[0]:
        count+=1
    return [(s[0], count)] + artcode_r(s[count:])


    # cas de base
    # recherche nombre de caractères identiques au premier
    # appel récursif

    return []
    

#### Fonction principale


def main():
    test_cases=["MMMMaaacXolloMM",
        "aaabbbcccaaa",
        "abc",
        "",
        "zzzzzzzzzz"]
    for test in test_cases:
        print(f"Test: {test}")
        print("Itératif:", artcode_i(test))
        print("Récursif:", artcode_r(test))
        print()    

if __name__ == "__main__":
    main()
