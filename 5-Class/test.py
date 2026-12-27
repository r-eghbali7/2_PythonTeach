from abc import ABC , abstractmethod


class sheap(ABC):
    @abstractmethod
    def area(slef):
        pass


class circal(sheap):
    def area(self, shoa):
        return 3.14 *(shoa**2)

class squer(sheap):
    def area(self, l_squer):
        return l_squer * 4

shapes = [squer(), circal()]
for item in shapes:
    print(item.area(4))