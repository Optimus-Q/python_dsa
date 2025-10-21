# dynamic sizing -> adding extra space every insert
# dynamic sizing -> prelocate extra storage, when capacity is full add few more, extrac till counter

from search import LinearSearch, BinarySearch

class Array():

    def __init__(self):
        self.__counter_index = 0
        self.__primaryds = [None]

    def insert(self, item):
        if self.__counter_index == 0:
            self.__primaryds[self.__counter_index] = item
            self.__counter_index+=1
        else:
            self.__primaryds = self.__primaryds+[item]
            self.__counter_index+=1

    def search(self, item, method = 'linear', delete = False):
        if method == 'linear':
            status, itemloc = LinearSearch(self.__primaryds, item, False).search()
            return item, itemloc, status
        if method == "binary" and delete == False:
            status, itemloc = BinarySearch(self.__primaryds, item, False).search()
            return item, itemloc, status
        if method == "binary" and delete == True:
            self.__delarray = BinarySearch(self.__primaryds, item, True).search()
            return self.__delarray
        
    def delete(self, item):
        self.__darray = self.search(item, method='binary', delete=True)
        return self.__darray


    def get(self):
        return self.__primaryds


