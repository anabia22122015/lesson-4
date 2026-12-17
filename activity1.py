# ---Assignment Operator (=) ---
feild1=120
feild2=85
feild3=150
feild4=95
feild5=110

total = feild1+ feild2+ feild3+ feild4+ feild5
average = total/5

print("total harvest  :",total,"kg")
print("average per feild  :",average,"kg")

price_per_kg=15
earnings=total* price_per_kg
print("total earnings  :Rs.",earnings)

#---floor division (//) and modulus (%)
bags = total // 25
leftover = total % 25

print("full bags packed  :",bags)
print("leftover grain  :",leftover,"kg")

#---comparison operators (<,>,==,>=)
last_year = 500
print("better than last year1? :",total >last_year)
print("same as last year ?  :",total== last_year)
print("at least as good?  :",total>= last_year)

#---assignment operators (+=, -=)---

total += 30
print("after bonus crop  :",total,"kg")

total -= 15
print("after seed reserve  :", total, "kg")

bags = total // 25
print("final bags packed :",bags)