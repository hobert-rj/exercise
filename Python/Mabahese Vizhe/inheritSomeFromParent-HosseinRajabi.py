class P:
    def __init__(self, a, b, c):
        self._a = a
        self._b = b
        self._c = c


class C(P):
    def __init__(self, a, b, c):
        super().__init__(a, b, c)
        del self._b


print(C(1, 2, 3).__dict__)


class P1:
    def __init__(self, a, **kwargs):
        self.a = a
        self.__dict__.update(kwargs)
        if "r" in self.__dict__:
            self.s = self.r * self.r * 3.14
            self.p = self.r * 2 * 3.14


class C1(P1):
    def __init__(self, a, c, **kwargs):
        super().__init__(a, **kwargs)
        self.c = c

a= C1(1, 3, b=4, r=5)
print(a.__dict__)

class Animal:
    def __init__(self):
        pass
        # ویژگی های مربوط به حیوان


class AnimalWithEye(Animal):
    def __init__(self):
        super().__init__()
        # ویژگی های چشم اضافه میشود
        
class Tiger(AnimalWithEye):
    def __init__(self):
        super().__init__()
        # ویژگی های پلنگ
        
class CaveFish(Animal):
    def __init__(self):
        super().__init__()
        # ویژگی های مربوط به ماهی کف دریا
        
        
print(Tiger().__dict__)
print(CaveFish().__dict__)