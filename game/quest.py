def save_quests(quests, path):
    f = open(path, "w", encoding="utf-8")
    for quete in quests:
        f.write(quete + "\n")
    f.close()

quetes = load_quests("quests.txt")
quetes.append("Open the Chest")
save_quests(quetes, "quests.txt")
print(load_quests("quests.txt"))

def log_level_up(level):
    f = open("journal.txt", "a", encoding="utf-8")
    f.write("Niveau atteint : " + str(level) + "\n")
    d.close()

log_level_up(4)