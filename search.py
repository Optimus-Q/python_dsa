class LinearSearch():

    def __init__(self, arrays, item):
        self.__arrays = arrays
        self.__item = item

    def search(self):
        for ix_, i in enumerate(self.__arrays):
            if i == self.__item:
                return True, ix_
        return False, None



class BinarySearch():

    def __init__(self, arrays, item, delete):
        self.__arrays = arrays
        self.__arrays.sort(reverse=False)
        self.__item = item
        self.__n = len(self.__arrays)
        self.__oe = 'even' if self.__n%2==0 else 'odd'
        self.__mid = int(self.__n/2) if self.__oe == "even" else int(self.__n/2)+1
        self.__midelement = self.__arrays[self.__mid]
        self.__searhdirection = 'right' if self.__midelement<= self.__item else 'left'
        self.__deletearray = delete
        
    
    def search(self):
        if self.__searhdirection == 'right' and self.__deletearray == False:
            self.__rightls = self.__arrays[self.__mid:]
            status, itemloc = LinearSearch(self.__rightls, self.__item).search()
            return status, self.__mid+itemloc
        elif self.__searhdirection == 'right' and self.__deletearray == True:
            self.__rightls = self.__arrays[self.__mid:]
            status, itemloc = LinearSearch(self.__rightls, self.__item).search()
            del self.__arrays[self.__mid+itemloc]
            return self.__arrays
        elif self.__searhdirection == "left" and self.__deletearray == False:
            self.__leftls = self.__arrays[:self.__mid+1]
            status, itemloc = LinearSearch(self.__leftls, self.__item).search()
            return status, itemloc
        elif self.__searhdirection == "left" and self.__deletearray == True:
            self.__leftls = self.__arrays[:self.__mid+1]
            status, itemloc = LinearSearch(self.__leftls, self.__item).search()
            del self.__arrays[itemloc]
            return self.__arrays

            

