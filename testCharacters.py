import string

def duplicate_count(text):
    lowerCaseList = text.lower()    
    listCharacters = string.ascii_lowercase + string.digits    
    listDuplicates = []    

    for char in listCharacters:        

        count = 0        

        for elem in lowerCaseList:      

            if (char == elem):                
                count += 1
            
            if (count > 1):            
                listDuplicates.append(elem)
                break

    return len(listDuplicates)

text = "ffgg"
print(duplicate_count(text))
