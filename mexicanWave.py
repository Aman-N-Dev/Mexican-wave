def wave(people):
    returnList = []
    for index in range(len(people)):
        temp = people.replace(people[index], people[index].upper(), 1)
        returnList.append(temp)
    return returnList

print(wave("hello"))