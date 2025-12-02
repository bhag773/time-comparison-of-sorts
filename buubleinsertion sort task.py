def bubble_sort():
    import random, time

    y = 20000
    items = [random.randint(0, 1000000000) for _ in range(y)]

    

    n = len(items) - 1
    swapped = True
    start = time.time()

    while swapped and n > 0:
        swapped = False
        for index in range(n):
            if items[index] > items[index + 1]:
                items[index], items[index + 1] = items[index + 1], items[index]
                swapped = True
        n -= 1

    end = time.time()
    return(end-start)

bubb_arr = []
for x in range(0,10):
    bubb = bubble_sort()
    bubb_arr.append(bubb)



def insertion_sort():
    
    import random,time
    
    y = 20000
    items = [random.randint(1,1000000000) for x in range(y) ]
    
    len_items = len(items)
    start = time.time()
    for index in range(1,len_items):
        current = items[index]
        index2 = index
    while index2> 0 and items[index2 -1 ] > current:
        items[index2] = items[index2-1]
        index2 = index2 -1
    items[index2] = current
    end = time.time()
    return(end-start)

    

ins_arr = []
for x in range(0,10):
    ins = insertion_sort()
    ins_arr.append(ins)




average_bubb = sum(bubb_arr) / 10
print(f"Average of bubble sort is ;{average_bubb}")

average_ins = sum(ins_arr) / 10
print(f"Average of insertion sort is ;{average_ins}")






