import csv
with open("SimLex-999/SimLex-999.tsv", "r") as csvfile :
    reader = csv.DictReader(csvfile, delimiter="\t") 
    liste_9 = {}
    liste_2 = {}
    for row in reader : 
        if float(row["SimLex999"]) > 9 :
            liste_9[float("".join(row["SimLex999"]))] = [row["word1"], row["word2"]]

        if float(row["SimLex999"]) < 2 :
            liste_2[float("".join(row["SimLex999"]))] = [row["word1"], row["word2"]]

print(sorted(liste_9.items()))
print("###### ------- #######")
print(sorted(liste_2.items()))