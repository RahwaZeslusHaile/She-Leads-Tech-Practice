def isNum(num):
    return isinstance(num,int) 


def flatten(values: list[list])-> int: 
    if len(values)== 0:
        return []
    store = []
    if isNum(values[0]) :
        store.append(values[0])
    else:
        store.extend(flatten(values[0]))
    store.extend(flatten(values[1:]))
    return store
print(flatten([1, [2, [3]], 4]))
print(flatten([[], [5]]))
print(flatten([]))
