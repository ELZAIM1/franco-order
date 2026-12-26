import re
text = "2 burger w 3 burger w 1 pepsi"
text1 = "Wa7ed burger w etnen pepsi"
numbers = {"wa7ed" : "1" , "etnen" :"2", "talata" : "3" }
menu = ["burger", "pepsi", "fries"]
def franco_extractor (text : str) ->dict  :
    finder = re.findall(r"(\d+)x? ([a-z\d]+)" , text)
    order = {}
    for qty, item in finder:
        order[item] = order.get(item, 0) + int(qty)

    for food in menu:
        if food in text and food not in order:
            order[food] = 1

    return order

def number_translator (numfranco : str)  : 
    numfranco = numfranco.lower()
    for words , digits in numbers.items() :
        numfranco = numfranco.replace(words, digits)
        
    return franco_extractor(numfranco)




assert number_translator("Wa7ed burger") == {"burger": 1}
assert number_translator("2 Burger w talata Pepsi") == {"burger": 2, "pepsi": 3}
assert number_translator("2 burger w 3 burger") == {"burger": 5}
assert number_translator("2x burger w 3x pepsi") == {"burger" : 2 , "pepsi" : 3}
assert number_translator("3ayez burger") == {"burger" : 1}