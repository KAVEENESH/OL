fn=open('deed.txt','r')
fn1=open('deeda.txt','w')
c=fn.readlines()
for i in range(1,len(c)+1):
    if (i%2!=0):
        fn1.write(c[i-1])
    else:
        pass
fn1.close()
fn1=open('deeda.txt','r')
c1=fn1.read()
print(c1)
fn.close()
fn1.close()