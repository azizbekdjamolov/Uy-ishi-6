#1.Book nomli sinf yaratib, unga muallif, nom va narx atributlarini berish.
class Book:
    def __init__(self,ism,oti,narxi):
        self.muallif=ism
        self.nom=oti
        self.narx=narxi
#2.Person nomli sinf yaratib, ism va yosh xususiyatlarini aniqlash.
class Person:
    def __init__(self,nom,age):
        self.ism=nom
        self.yosh=age
    def __str__(self):
        return f"{self.ism} Assalomu aleykum sizning yoshingiz {self.yosh}"
#3. 3.Rectangle nomli sinf yaratib, uzunlik va kenglik asosida maydonni hisoblash metodini yozish.
class Rectangle:
    def __init__(self,uzun,keng):
        self.uzunlik=uzun
        self.kenglik=keng
    def __str__(self):
        natija=self.uzunlik*self.kenglik
        return str(natija)
print(Rectangle(12,2))
#4.Sinf yaratib, unga init metodini qo‘shish va obyekt orqali sinfni tekshirish
class Sinf:
    def __init__(self,name,age):
        self.ism=name
        self.yosh=age
talaba1=Sinf("Azizbek",13)
print(talaba1.ism)
print(talaba1.yosh)
#5.Obyektlar orasida farqlarni tushunish uchun ikkita sinf yaratib, ularni solishtirish.
class Sinf:
    def __init__(self,name,age):
        self.ism=name
        self.yosh=age
talaba1=Sinf("Azizbek",13)
print(talaba1.ism)
print(talaba1.yosh)
class Sinf1:
    def __init__(self,name,age):
        self.ism=name
        self.yosh=age
talaba2=Sinf1("Azizbek2",132)
print(talaba2.ism)
print(talaba2.yosh)
print(talaba1.ism==talaba2.ism)
print(talaba1.yosh==talaba2.yosh)