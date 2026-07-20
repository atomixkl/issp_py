Shop = '"Райські тваринки"'                         # Сюжетик в магазині
Coins = 4000
text_prodavcya = f"Вітаємо у нашому магазині {Shop}"
text_pokupnuka = f"Вітаю, у вас магазин {Shop} дуже гарний!" 
text_prodavcya1 = "Так, дякую вам"
print(text_prodavcya)
print(text_pokupnuka)
print(text_prodavcya1)
vidpovid1 = input("Чи є у вас ліцензія?: ").lower().strip()
maje_licenziju = vidpovid1 in ["yes", "yeah", "y", "positive", "ye", "true", "of course", "ofc", "yep", "та", "так", "йес", "позитивно"]
vidpovid2 = input("Чи є у вас досвід?: ").lower().strip()
maje_dosvid = vidpovid2 in ["yes", "yeah", "y", "positive", "ye", "true", "of course", "ofc", "yep", "та", "так", "йес", "позитивно"]
vidpovid3 = input("Чи є у вас простір?: ").lower().strip()
maje_prostir = vidpovid3 in ["yes", "yeah", "y", "positive", "ye", "true", "of course", "ofc", "yep", "та", "так", "йес", "позитивно"]
pet1 = "кота"
pet2 = "собаку"
pet3 = "аксолотля"
pet4 = "exotic"
cina_pet1 = 1000
cina_pet2 = 2000
cina_pet3 = 1500
cina_pet4 = 5000

text_pokupnuka2 = f"Я б хотів отримати {pet1}, скільки це буде коштувати?"
text_pokupnuka3 = f"Я б хотів отримати {pet2}, скільки це буде коштувати?"
text_pokupnuka4 = f"Я б хотів отримати {pet3}, скільки це буде коштувати?"
text_pokupnuka5 = f"Я б хотів отримати {pet4}, скільки це буде коштувати?"

text_prodavcya2 = f"Це буде коштувати {cina_pet1} гривень."
text_prodavcya3 = f"Це буде коштувати {cina_pet2} гривень."
text_prodavcya4 = f"Це буде коштувати {cina_pet3} гривень."
text_prodavcya5 = f"Це буде коштувати {cina_pet4} гривень."
prodavec_tvarynky = "У нас є кіт, собака, аксолотль та exotic, що б ви хотіли обрати?"

text_tvarynka1 = "І також для цієї тваринки вам потрібні ліценція та простір."
text_tvarynka2 = "І також для цієї тваринки вам потрібні ліценція, досвід та простір."

while True:
    print(prodavec_tvarynky)
    vidpovid = input("Що б я хотів обрати?: ").lower().strip()
    if vidpovid in ["кіт", "кота", "кішку", "котика"]:
        print(text_pokupnuka2)
        print(text_prodavcya2)
        print(text_tvarynka1)
        break
    elif vidpovid in ["собачку", "собаку", "собака"]:
        print(text_pokupnuka3)
        print(text_prodavcya3)
        print(text_tvarynka1)
        break
    elif vidpovid in ["акселотль", "акселотля", "аксолотля", "аксолотлика"]:
        print(text_pokupnuka4)
        print(text_prodavcya4)
        print(text_tvarynka1)
        break
    elif vidpovid in ["exotic"]:
        print(text_pokupnuka5)
        print(text_prodavcya5)
        print(text_tvarynka2)
        break
    else:
        print("Перепрошую, але нас немає такої тваринки")
text_sho_je1 = "ліцензія"
text_sho_je2 = "простір"
text_sho_je3 = "досвід"
pidsupok_sho_je = ""

if maje_licenziju:
    pidsupok_sho_je += text_sho_je1 + ", " 
if maje_prostir:
        pidsupok_sho_je += text_sho_je2 + ", "
if maje_dosvid:
        pidsupok_sho_je += text_sho_je3 + ", "
if pidsupok_sho_je != "":
    print("У мене є " + pidsupok_sho_je[:-2] + '.')
else:
    print("У мене немає ліцензії, простору та досвіду")
    print("Перепрошую, але ви не можете отримати тваринку в такому випадку")












