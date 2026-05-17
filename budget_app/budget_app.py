class Category:
  def __init__(self, name):
    self.name = name
    self.ledger = []


  def __str__(self):
    res = f"{self.name:*^30}\n"
    for item in self.ledger:
      desc = item['description'][:23]
      amount = item['amount']

      res += f"{desc:23}{amount:>7.2f}\n"

    res += f"Total: {self.get_balance()}"


    return res




# *************Food*************
# initial deposit        1000.00
# groceries               -10.15
# restaurant and more foo -15.89
# Transfer to Clothing    -50.00
# Total: 923.96

  def deposit(self, add, info=""):
    self.ledger.append({'amount': add, 'description': info})
    

  def withdraw(self, out, info=""):
    self.ledger.append({'amount': -out, 'description': info})
    all_amounts = sum([item['amount'] for item in self.ledger])
    if all_amounts > 0:
      return True
    else:
      return False

  
  def get_balance(self):
    all_amounts = sum([item['amount'] for item in self.ledger])  #comprehension list
    return all_amounts

   

 
  def transfer(self, amount, category):
    if self.check_funds(amount):
      self.withdraw(amount, f"Transfer to {category.name}")
      category.deposit(amount, f"Transfer from {self.name}")
      return True
    return False
    

  def check_funds(self, amount):
    # all_amounts = sum([item['amount'] for item in self.ledger])
    # if all_amounts > 0:
    #   return True
    # else:
    #   return False
    return self.get_balance() >= amount

food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'restaurant and more food for dessert')
clothing = Category('Clothing')
food.transfer(50, clothing)
print(food)
print(clothing)


# print(skuska.withdraw(10))
# skuska.deposit(42, 'vyplata')
# print(skuska.withdraw(80))
# # print(skuska)
# print(skuska.get_balance())
# print(skuska.check_funds())





  





# Mali by ste mať Category triedu, ktorá akceptuje meno ako argument.

# Trieda Category by mala mať atribút inštancie ledger, ktorým je zoznam a ktorý by obsahoval zoznam transakcií.

# Trieda Category by mala mať nasledujúce metódy:

# Metóda deposit, ktorá akceptuje množstvo a voliteľný popis. Ak nie je zadaný žiadny popis, mala by byť predvolene nastavená na prázdny reťazec. Metóda by mala do ledgerzoznamu pridať objekt vo forme {'amount': amount, 'description': description}.
# Metóda withdraw, ktorá akceptuje sumu a voliteľný popis (predvolene prázdny reťazec). Metóda by mala uložiť ledger zadanú sumu ako záporné číslo a mala by vrátiť hodnotu, True ak bol výber úspešný a False v opačnom prípade.
# Metóda get_balance, ktorá vracia aktuálny zostatok kategórie na základe ledger.
# Metóda transfer, ktorá prijíma sumu a inú Category inštanciu, vyberá sumu s popisom description (description) Transfer to [Destination], vkladá ju do inej kategórie s popisom description (description) Transfer from [Source], kde [Destination] a [Source] by mali byť nahradené názvom cieľovej a zdrojovej kategórie. Metóda by mala vrátiť hodnotu, True keď je prevod úspešný, a False v opačnom prípade.
# Metóda check_funds, ktorá prijíma sumu a vracia hodnotu, False a k presiahne zostatok alebo True nie. Túto metódu musia používať metódy withdraw a transfer.
# Keď Category sa objekt vytlačí, mal by:

# Zobraziť riadok s názvom kategórie s dĺžkou 30 znakov, pričom názov kategórie bude umiestnený v strede medzi *znakmi.
# Uveďte každú ledgerpoložku s maximálne 23 znakmi jej popisu zarovnaného doľava a sumou zarovnanou doprava (dve desatinné miesta, maximálne 7 znakov).
# Zobraziť posledný riadok Total: [balance], kde [balance]má byť nahradené celkovým súčtom kategórie.
# Tu je príklad použitia:

# food = Category('Food')
# food.deposit(1000, 'initial deposit')
# food.withdraw(10.15, 'groceries')
# food.withdraw(15.89, 'restaurant and more food for dessert')
# clothing = Category('Clothing')
# food.transfer(50, clothing)
# print(food)
# A tu je príklad výstupu:
 
# *************Food*************
# initial deposit        1000.00
# groceries               -10.15
# restaurant and more foo -15.89
# Transfer to Clothing    -50.00
# Total: 923.96
# Category Mimo triedy s názvom by ste mali mať funkciu create_spend_chart(categories), ktorá vracia reťazec stĺpcového grafu. Na vytvorenie grafu:

categories = ['food', 'food', 'auto'] 
spent_amounts = [10.15, 45.89, 90.43] 

merget_spent = {}
percentages = [] 

for cat, amt in zip(categories, spent_amounts):
  merget_spent[cat] = merget_spent.get(cat, 0) + amt

final_categories = list(merget_spent.keys())
final_spent_amounts = list(merget_spent.values())


for category, amount in zip(final_categories, final_spent_amounts):
  total_sum = sum(final_spent_amounts)
  suma = (((amount / total_sum) * 100) // 10) * 10
  print(f"Na {category} minula {amount}") 
  print(int(suma))
  percentages.append(int(suma))
print(percentages)


# def create_spend_chart():
#   print(food)
#   headline = f"{' Percentage spent ':*^30}\n"
#   for i in range(100,-1, -10):
#     headline += f"{i:>3}|"
#   for p in percentages:
#     if p >= i:
#       headline += " o "
#     else:
#       headline += "   "
#     headline += " \n"
#   return headline

def create_spend_chart(categories):
  # 1. Sem daj tvoj kód na výpočet total_sum a zoznamu percentages
  
  headline = "Percentage spent by category\n" # Podľa zadania presne tento text
  
  for i in range(100, -1, -10):
    headline += f"{i:>3}|" # Pridáš číslo a čiaru (BEZ \n)
    
    # VNÚTORNÝ CYKLUS (vložený sem):
    for p in percentages:
      if p >= i:
        headline += " o "
      else:
        headline += "   "
    
    # Až teraz, keď prešiel všetky kategórie v jednom riadku, odskoč na nový:
    headline += " \n" # Podľa zadania: medzera na konci + nový riadok

  # Pod týmto bude nasledovať čiara ----
  max_len = max(len(name) for name in categories)
  print(max_len)

  for i in range(max_len):
    medzera = " "
    for p in categories:
      if len(p) <= i:
        medzera += "   "
      else:
        medzera += f"{p[i]:>3}"
    # return medzera
  return headline

  



print(create_spend_chart(categories))
# Začnite s názvom Percentage spent by category.
# Percentá vypočítajte iba z výberov, nie z vkladov. Percento by malo byť percentom sumy vynaloženej na každú kategóriu k celkovej sume vynaloženej na všetky kategórie (zaokrúhlené nadol na najbližších 10).

# Označte os y od 100zdola do 0v krokoch po 10.
# Použite oznaky pre pruhy.
# Za posledný takt vložte vodorovnú čiaru dva medzery.
# Názvy kategórií napíšte vertikálne pod čiaru.
# Táto funkcia bude testovaná až so štyrmi kategóriami.

# Uistite sa, že rozstupy sú presne zhodné s výstupom príkladu:

# Percentage spent by category
# 100|          
#  90|          
#  80|          
#  70|          
#  60| o        
#  50| o        
#  40| o        
#  30| o        
#  20| o  o     
#  10| o  o  o  
#   0| o  o  o  
#     ----------
#      F  C  A  
#      o  l  u  
#      o  o  t  
#      d  t  o  
#         h     
#         i     
#         n     
#         g     
# POZNÁMKA: Otvorte konzolu prehliadača pomocou klávesu F12, aby ste videli podrobnejší výstup testov.


# names = ["Michal", "Stefania", "Adam", "Household"]

# max_len = max(len(name) for name in names)

# for i in range(max_len):
#   medzera = " "
#   for p in names:
#     if len(p) <= i:
#       medzera += "   "
#     else:
#       medzera += f"{p[i]:>3}"
#   print(medzera)

  




  









