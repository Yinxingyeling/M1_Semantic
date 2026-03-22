# Calculer la distance de similarité via NLTK : path, lch, wup
from nltk.corpus import wordnet as wn
import csv

paires = [
    ["vanish", "disappear", 9.8],
    ["bizarre", "strange", 9.37],
    ["attorney", "lawyer", 9.35],
    ["inform", "notify", 9.25],
    ["adversary", "opponent", 9.05],
    ["student", "professor", 1.95],
    ["god", "devil", 1.8],
    ["keep", "give", 1.05],
    ["modern", "ancient", 0.73],
    ["bad", "great", 0.35],
]

## Créer le flchier res.txt => listes des synsets()
# for num in range(len(paires)) :
    # # Stock les mots
    # tok1 = paires[num][0]
    # tok2 = paires[num][1]

    # # Utilisation de wn
    # word1 = wn.synsets(tok1)
    # word2 = wn.synsets(tok2)

    ## Afflcher résultat -> rangé dans dico
    # print(word1)
    # print(word2)
    # print() # dans le terminal : python distance_similarity.py > res_synsets.txt

dico = [
    {"disappear" : wn.synset("disappear.v.01")},
    {"vanish" : wn.synset("vanish.v.02")},

    {"bizarre" : wn.synset("bizarre.s.01")},
    {"strange" : wn.synset("strange.s.01")},

    {"lawyer" : wn.synset("lawyer.n.01")},
    {"attorney" : wn.synset("lawyer.n.01")}, # n'a que lawyer

    {"inform" : wn.synset("inform.v.01")},
    {"notify" : wn.synset("advise.v.02")}, # n'a que advise

    {"adversary" : wn.synset("adversary.n.01")},
    {"opponent" : wn.synset("opposition.n.04")}, # opponent est un s

    {"student" : wn.synset("student.n.01")},
    {"professor" : wn.synset("professor.n.01")},

    {"god" : wn.synset("god.n.01")},
    {"devil" : wn.synset("devil.n.02")},

    {"keep" : wn.synset("keep.v.01")},
    {"give" : wn.synset("give.v.01")},

    {"modern" : wn.synset("modern.n.01")},
    {"ancient" : wn.synset("ancient.n.01")},

    {"bad" : wn.synset("bad.n.01")},
    {"great" : wn.synset("great.n.01")}, 
]

with open("result.csv", "w", newline="") as csvfile :
    champs = ["Word1", "Word2", "SimLex-999", "Path", "Lch", "Wup"]
    writer = csv.DictWriter(csvfile, fieldnames=champs, delimiter=",")
    writer.writeheader()

    count = 0 # Itérer les paires de mots dans dico 
    num = 0 # Itérer dans paires -> match SimLex-999
    while count < 20 : # 10 paires donc 20 mots
        word1 = [v for v in dico[count].values()]
        word2 = [v for v in dico[count+1].values()]

        # Calcul de distance de similarité
        path = wn.path_similarity(word1[0], word2[0])
        lch = wn.lch_similarity(word1[0], word2[0])
        wup = wn.wup_similarity(word1[0], word2[0])

        print(f"{word2} - {word1} : path={path} | lch={lch} | wup={wup}")
        
        # Ecrit dans csvfile
        key1 = [k for k in dico[count].keys()]
        key2 = [k for k in dico[count+1].keys()]

        writer.writerow({"Word1" : key1[0], "Word2" : key2[0], "SimLex-999" : paires[num][2], "Path" : path, "Lch" : lch, "Wup" : wup})

        count += 2 # ne pas répéter les mots déjà vu
        num += 1

print("Résultat sauvegardé dans result.csv.")