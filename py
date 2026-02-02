#text type - str
#num type - int,float,complex
#data type 
#1.list
#2. tuple
#3.set
#4. dictionary

#list []
#changable,allows duplicate elements
#v = [1,2,3,4,5]
#v.append(7) #add element at the end
#v.insert(2,10) #add element at specific position
#v.pop() #removes last element
#v.remove(3) #removes specific element
#v.sort() #sorts the list
#v.clear() #removes all elements
#v.extend([8,9,10]) #adds multiple elements at the end
#print(len(v))
#print(sum(v))

#tuple ()
#unchangable,allows duplicate elements
#t = (0,1,3,2,4,5)
#print(t.count(2)) #counts occurrences of an element
#print(t.index(4)) #returns index of an element
#print(len(t))
#print(sum(t))
#print(max(t))
#print(min(t))

#set {}
#changable,does not allow duplicate elements
#s = {1,2,3,4,5}
#t = {7,8,9,11,12}
#s.add(6) #adds element
#s.remove(3) #removes specific element
#s.pop() #removes random element
#s.clear() #removes all elements
#s.update(t) #combines two sets
#print(s)

#dictionary {}
#changable,does not allow duplicate keys
#d = {'name':'Alice','age':30,'city':'New York'}
#d['age'] = 31 #updates value
#d['country'] = 'USA' #adds new key-value pair
#d.pop('city') #removes key-value pair
#print(d)
