** start of main.py **

def speeding(speeds, limit):
    listsOfCars=[]
    num=0
    newlist=[]
    while num<len(speeds):

        if speeds[num]>limit:
            listsOfCars.append(speeds[num])
        num+=1

    n=0
    count=0
    while n<len(listsOfCars):
        count=listsOfCars[n]-limit
        n+=1
        newlist.append(count)
       
    
     # compute average if there are speeding cars
    if newlist:
        avg = sum(newlist) /len(newlist)
    else:
        avg = 0

   
    return  [len(newlist), avg]


** end of main.py **

