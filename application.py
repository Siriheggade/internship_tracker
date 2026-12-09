def app(application):
    count={}
    for i in application.values():
        if i in count:
           count[i] +=1
        else:
           count[i] = 1
    return count 
    

a = {}
n = int(input("enter number of companies: "))
for i in range(n):
    c = input("enter company name: ")
    s = input("enter status of application: ")
    a[c] = s
print(app(a))