class Array():

    def __init__(self, arraysize):

        self.__n = arraysize
        self.els = [None]*self.__n
        self.__counter_item = 0

    def insert(self, insert_item):
        self.els[self.__counter_item] = insert_item
        self.__counter_item+=1

    def search(self, search_item):
        # array cannot be empty
        for ix_, i in enumerate(self.els):
            if i == search_item:
                return i, ix_
        return search_item, None
    
    def delete(self, delete_item):
        # search item, and use index to delete the item
        __i, __ix = self.search(delete_item)
        if __ix == None:
            return None
        else:
            self.els = self.els[:__ix]+self.els[__ix+1:]
            self.__counter_item-=1
            return True
        
    def traverse(self, return_type = 'print'):
        if return_type == 'print':
            for i in self.els:
                print(i)
            return "Print sucessfull"
        elif return_type == 'val':
            return self.els

