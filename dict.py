import random, string
a={}
students={
"name":"Pooja",
"age":35,
"favorite subject":"networking",
"favorite places":["somnath","delhi","okha","surat"],
"address":{
    "permanent":"sonipat",
    "temperary":"vizag",
},
"favorite subject":"DE"

}
students["name"]="Pooja Chhikara"
del students["age"]
students["favorite color"]="teal"
print (students["address"]["permanent"])
# students={}
print (students)
if "name" in students.keys():
    print ("yes")
if "teal" in students.values():
    print ("yes")
for i in students:
    print (i,students[i])

for i in students.values():
    print (i)    