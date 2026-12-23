import json
import yaml
import os

# deserializacja
# 


class Parser():
    pass

class ParserJSON(Parser):
    def parse(self, filePath):
        with open(filePath, "r", encoding="utf-8") as fileJson:
            file = json.load(fileJson)
        return file

    def is_valid(filePath):
        return filePath.endswith(".json")

class ParserYAML(Parser):
    def parse(self, filePath):
        with open(filePath, "r", encoding="utf-8") as fileYaml:
            file = yaml.load(fileYaml, Loader=yaml.FullLoader)        
        return file

    def is_valid(filePath):
        return filePath.endswith(".yml") | filePath.endswith(".yaml")
            
def start():
    filePath: str = get_database_file()
    parser = get_parser(filePath)
    data: dict = parser.parse(filePath)
    quiz(data)

def get_database_file():
    databasePath: str = "database/"
    dirContent: list = os.listdir(databasePath)
    print("Wybierz bazę danych z podanych poniżej: ")

    for i in range(len(dirContent)):
        if dirContent[i].endswith(".yml") | dirContent[i].endswith(".yaml") | dirContent[i].endswith(".json"):
            print(f"{i+1}. {dirContent[i]}")
    while True:
        try:
            chosenFile = dirContent[check_for_int("Wybieram: ")-1]
            break
        except (ValueError, IndexError):
            print("\nNieznaleziono pliku!\n")

    filePath = (databasePath+chosenFile)
    return filePath    

def get_parser(filePath):
    parsers: list = [ParserJSON, ParserYAML]
    for parser in parsers:
        if parser.is_valid(filePath):
            return parser()

def quiz(database):
    correct: int = 0
    maxPoints: int = 0

    databaseQ = database["questions"]
    print(f"Załadowano bazę danych: {database["name"]}")
    for i in range(len(databaseQ)):
        print(f"\nPytanie {i+1}:\n{databaseQ[i]["cnt"]}")
        maxPoints += 1
        for j in range(len(databaseQ[i]["ans"])):
            print(f"Odpowiedź {j+1}: {databaseQ[i]["ans"][j][0]}")

        while True:
            ans = check_for_int("\nPodaj numer odpowiedzi: ") - 1

            try:
                if databaseQ[i]["ans"][ans][1]:
                    print("Dobrze")
                    correct += 1
                    break

                else:
                    print("Niestety nie :c")
                    break

            except (IndexError):
                print("\nNie ma takiej odpowiedzi!\n")
    summary(correct, maxPoints, (correct/maxPoints)*100)

def summary(correct, max, precentage):
    lowerBar: list = [0, 45, 57, 71, 85, 95]
    upperBar: list = [44, 56, 70, 84, 95, 100]
    grades: list = ["1", "2", "3", "4", "5", "6"]
    opinions: dict = {
        "1": "wstyd.",
        "2": "siadaj dwója, przynajmniej zdajesz.",
        "3": "dobrze jest.",
        "4": "moje gratulacje!",
        "5": "świetnie!",
        "6": "co ty tu robisz!?"
    }
    
    print(f"Gratulacje użytkowniku zdobyłeś {correct} dobrych odpowiedzi ze wszystkich {max}. ({round(precentage, 2)}%)")
    for i in range(len(grades)):
        if lowerBar[i] <= precentage <= upperBar[i]:
            grade = grades[i]
            

    
    print(f"Twoja ocena to {grade}, {opinions[grade]}")



def check_for_int(text):
    while True:
        userInput: str = input(text)

        if userInput.lower() == "q":
            print("\nDo widzenia!\n")
            quit(0)

        try:
            convInt = int(userInput)
            break

        except (ValueError):
            print("\nNieprawidłowa liczba!\n")

    return convInt


start()