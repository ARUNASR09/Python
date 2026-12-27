#0,1,2,3 are keys 
data = {0:12,1:15,2:18,3:10}
print(data[2])


#if we try to access now using index instead of keys we get error
data = {'aruna':3135952207,'suman':7039633576,'krithik':5173156878}
#print(data[2])
#KeyError: 2

#we can access in below ways to get values
print(data['aruna'])
print(data.get('aruna'))

# when we try to access the key that does not exist,it returns None
print(data.get('1'))
#None

# when we found returns value ,not found will return provided value 
print(data.get('1','Not found'))
#Not found

data = {'aruna':3135952207,'suman':7039633576,
        'krithik':5173156878,'aruna':'7039633576'}
print(data)
#{'aruna': '7039633576', 'suman': 7039633576, 'krithik': 5173156878}

#From above result set , 
#we see that keys are unique which means set, 
#but values are repeated which means list, so can dict be created with set and list

keys = {'aruna','suman','Krithik'}
values = [22,53,14]
dict1 = dict(zip(keys,values))
print(dict1)
#{'Krithik': 22, 'aruna': 53, 'suman': 14}

#see the above result set , aruna is not mapped to 22,and so on
#to mapp correctly we need to use list for keys too
keys = ['aruna','suman','Krithik']
values = [22,53,14]
dict1 = dict(zip(keys,values))
print(dict1)
#{'aruna': 22, 'suman': 53, 'Krithik': 14}

dict1.pop('Krithik')
print(dict1)
#{'aruna': 22, 'suman': 53}

del dict1['suman']
print(dict1)
#{'aruna': 22}

data = {'js':'vscode','python':['vscode','pycharm','jupNotebook'],'Java':{'Core':'vscode','spring':'IIJ'}}
print(data)
#{'js': 'vscode', 'python': ['vscode', 'pycharm', 'jupNotebook'], 'Java':{'Core': 'vscode', 'spring': 'IIJ'}}
print(data['js'],data['python'],data['Java']['Core'])
#vscode ['vscode', 'pycharm', 'jupNotebook'] vscode