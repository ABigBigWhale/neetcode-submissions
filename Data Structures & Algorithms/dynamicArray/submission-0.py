class DynamicArray:
    
    def __init__(self, capacity: int):
        self._capa = capacity
        self._array = [None] * capacity
        self._size = 0

    def get(self, i: int) -> int:
        if i < 0 or i >= self._capa:
            raise ValueError(f'Invalid index {i}')
        if self._size == 0 or self._array[i] == None:
            raise ValueError(f"No element at {i}")

        return self._array[i]


    def set(self, i: int, n: int) -> None:
        if i < 0 or i >= self._size:
            raise ValueError(f'Invalid index {i}')
        
        if self._size == 0 or self._array[i] == None:
            should_inc = True
        
        self._array[i] = n


    def pushback(self, n: int) -> None:
        if self._size >= self._capa:
            self.resize()
        
        self._array[self._size] = n
        self._size += 1


    def popback(self) -> int:
        if self._size == 0:
            raise RuntimeError("Array is already empty")
        
        retval = self._array[self._size - 1]
        self._size -= 1
        return retval
 

    def resize(self) -> None:
        new_array = [None] * self._capa
        self._array = self._array + new_array
        self._capa *= 2


    def getSize(self) -> int:
        return self._size
        
    
    def getCapacity(self) -> int:
        return self._capa
