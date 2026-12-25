import re
text = "2 burger w 3 burger w 1 pepsi"
text1 = "Wa7ed burger w etnen pepsi"
numbers = {"wa7ed" : "1" , "etnen" :"2", "talata" : "3" }

def franco_extractor (text : str) ->dict  :
    finder = re.findall(r"(\d+) ([a-z\d]+)" , text)
    order = {}
    for qty, item in finder:
        order[item] = order.get(item, 0) + int(qty)
    return(order)

def number_translator (numfranco : str)  : 
    numfranco = numfranco.lower()
    for words , digits in numbers.items() :
        numfranco = numfranco.replace(words, digits)
            # print(words)
    return franco_extractor(numfranco)




assert number_translator("Wa7ed burger") == {"burger": 1}
assert number_translator("2 Burger w talata Pepsi") == {"burger": 2, "pepsi": 3}
assert number_translator("2 burger w 3 burger") == {"burger": 5}