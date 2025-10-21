'''from array_diy import Array


arr_ = Array(5)

arr_.insert(55)
arr_.insert(15)
arr_.insert(25)
arr_.insert(35.25)
arr_.insert('roy')
arr_.delete(delete_item=25)
print
print(arr_.traverse('print'))'''

'''print(arr_.els)
print(arr_.search(search_item=25))
print(arr_.delete(delete_item=25))
print(arr_.els)
print(arr_.traverse('print'))
print(arr_.traverse('val'))'''


from array_dyna import Array

arr_ = Array()

arr_.insert(1)
arr_.insert(2)


arr_.insert(3)
arr_.insert(4)
arr_.insert(5)


print(arr_.search(4, method='binary'))

print(arr_.delete(4))

print(arr_.delete(5))

print(arr_.delete(1))

'''print('even' if 5%2==0 else 'odd')

ls = [4,2,3]
ls.sort(reverse=False)
print(ls)'''