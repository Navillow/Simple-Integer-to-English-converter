"""
A function that will take an input of an integer and return the string of the English words, currently up to 999 Vigintillion. If you need more than that, you can add them to the prefix array.

"""

def intToWord(num):
  if num == 0:
    return("Zero")
  
  numChunks = []
  
  prefixCounter = 0
  
  word = ""
  
  numString = str(num)
  
  #Testing
  #print("numstring " + str(len(numString)))
  
  while len(numString) > 3:
    split = numString[-3:]
    
    numChunks.insert(0, split)
    
    numString = numString[0:-3]
    
    prefixCounter = prefixCounter + 1
  
  numChunks.insert(0, numString)
  
  '''Testing
  print("Num Chunks " + str(numChunks))
  
  print(prefixCounter)
  
  print(len(numChunks)-1)
  '''
  
  numberDict = {"0": "", "1": "One ", "2": "Two ", "3": "Three ", "4": "Four ", "5": "Five ", "6": "Six ", "7": "Seven ", "8": "Eight ", "9": "Nine " }
  
  tensDict = {"0": "", "2": "Twenty ", "3": "Thirty ", "4": "Fourty ", "5": "Fifty ", "6": "Sixty ", "7": "Seventy ", "8": "Eightty ", "9": "Ninty " }
  
  teenDict = {"0": "Ten ", "1": "Eleven ", "2": "Twelve ", "3": "Thirteen ", "4": "Fourteen ", "5": "Fifteen ", "6": "Sixteen ", "7": "Seventeen ", "8": "Eightteen ", "9": "Ninteen " }
  
  prefixArray = ["", "Thousand ", "Million ", "Billion ", "Trillion ", "Quadrillion ", "Quintillion ", "Sextillion ", "Septillion ", "Octillion ", "Nonillion ", "Decillion ", "Undecillion ", "Duodecillion ", "Tredecillion ", "Quattuordecillion ", "Quindecillion ", "Sexdecillion ", "Septendecillion ", "Octodecillion ", "Novemdecillion ", "Vigintillion "]
    
  
  for i in range(0, len(numChunks)):
    #print("Range " + str(range(0,len(numChunks))))
    
    #Testing
    #print("lenght of nunChunks " + str(len(numChunks[i])))
    if (len(numChunks[i]) == 1):
        word = word + (numberDict[numChunks[i][0]] + prefixArray[prefixCounter])
        
        prefixCounter = prefixCounter - 1
    
    elif (len(numChunks[i]) == 2):
        
        #print("numChunks[i][0] = " + numChunks[i][0])
        
        if ((numChunks[i][0]) == "1"):
            #print("entered if")
            currentSet = numChunks[i]
            
            #print("currentSet first element " + str(currentSet))
            
            word = word + (teenDict[currentSet[1]] + prefixArray[prefixCounter])
            
            prefixCounter = prefixCounter - 1
        else:
            #print("entered else")
            word = word + (tensDict[numChunks[i][0]] + numberDict[numChunks[0][1]] + prefixArray[prefixCounter])
            
            prefixCounter = prefixCounter - 1
      
    else:
        #print("working")
        currentSet = numChunks[i]
        
        #print("CurrentSet " + currentSet)
      
        if currentSet[0] != "0":
            word = word + (numberDict[currentSet[0]] + "Hundred ")
      
        if currentSet[1] == "1":
            word = word + (teenDict[currentSet[2]] + prefixArray[prefixCounter])
        
            prefixCounter = prefixCounter - 1
      
        else:
            word = word + (tensDict[currentSet[1]] + numberDict[currentSet[2]] + prefixArray[prefixCounter])
        
            prefixCounter = prefixCounter -1
        
  
  return(word)
'''
Testing
print(intToWord(527))
#Five Hundred Twenty Seven

print("===")

print(intToWord(1346890))
#One Million Three Hundred Forty Six Thousand Eight Hundred Ninty

print("===")

print(intToWord(17560577075524156))
# Seventeen Quadrillion Five Hundred Sixty Trillion Five Hundred Seventy Seventy Billion
# Seventy Five Million Five Hundred Twenty Four Thousand One Hundred Fifty Six
'''

stopValue = False

while stopValue != True:
  print("Enter an integer to see its English representation.")
  print(" ")
  try:
    response = int(input())
    print(" ")
    print("Your integer is " + intToWord(response))
    print("   ")
    
    print("Enter stop, if you would like to stop.")
    checker = input()
    if checker == "stop":
      stopValue = True
    
  except ValueError:
    print("Please enter an integer")
  
print("Thank you for using this function.")