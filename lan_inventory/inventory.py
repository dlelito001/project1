digits = 0
currentRow = 1
valid = 0
invalid = 0
invalidRows = []

import csv

with open('devices.csv', mode='r', newline='', encoding='utf-8') as file:
    reader = csv.reader(file)
    next(reader,None)
# IPv4 test
    print("Checking IPv4 addresses in file: %s..." % reader)
    for iprow in csv.reader(file):
     address = iprow[1]
     addressSplit = address.split(".")
     currentRow+= 1
     for x in range(len(addressSplit)):
      if addressSplit[x].isdigit() == True:
       addressSplit[x] = int(addressSplit[x])
       digits+=1
      else:
       print("Row:%d Octet %d. (%s) in IPv4(%s) is not a digit!" % (currentRow,x+1, addressSplit[x], addressSplit))
       invalid+=1
       invalidRows.append(currentRow)
       break
     if digits == 4:
      digits = 0
      for x in range(len(addressSplit)):
       if addressSplit[x] > 255 or addressSplit[x] < 0:
        print("Row:%d Octet %d is out of range in address: %s!" % (currentRow, addressSplit[x], addressSplit))
        invalid+=1
        invalidRows.append(currentRow)
        break
       else:
        continue
      print("Row:%d This address(%s) is fine." % (currentRow,addressSplit))
      valid+=1
     else:
      print("Row:%d This IPv4(%s) has not all octets as digits." % (currentRow, addressSplit))
#MAC address test
with open('devices.csv', mode='r', newline='', encoding='utf-8') as file:
    reader = csv.reader(file)
    next(reader,None)
    print("\nChecking MAC addresses in file %s" % reader)
    currentRow = 1
    digits = 0
    macCheck = ['1','2','3','4','5','6','7','8','9','0','a','b','c','d','e','f']
    for macrow in csv.reader(file):
     error = 0
     mac = macrow[2]
     macSplit = mac.split(":")
     currentRow+=1
     for hex in macSplit[0:]:
      macLength = 0
      if len(macSplit) != 6:
       print("Row:%d This MAC address(%s) doesn't have 6 pairs" % (currentRow, macSplit))
       error = 1
       break
      for hexLetter in hex:
       macLength +=1
       if hexLetter not in macCheck:
        print("Row:%d This octet(%d) of MAC address is not in range" % (currentRow, x))
        error = 1
        break
       else:
        continue
      if macLength != 2:
        print("Row:%d This hex(%s) of MAC address(%s) is in wrong shape." % (currentRow, hex, macSplit))
        error = 1
        break
     if error != 1:
      print("Row:%d This MAC address(%s) is fine." % (currentRow, macSplit))
     else:
      invalid+=1
      if currentRow not in invalidRows:
       invalidRows.append(currentRow)

print("\nDone checking addresses. Printing summary...\nValid addresses: %d Invalid addresses: %d\nFor errors, Try checking rows: %s\nSaving report file..." % (valid,invalid,invalidRows))
