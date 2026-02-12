class Person:
    def __init__(self, nama, jenis_kelamin, umur):
        self.nama = nama 
        self.jenis_kelamin = jenis_kelamin
        self.umur = umur
    
class Karyawan(Person):
    def __init__(self, nama, jenisKelamin, umur, gaji):
        super().__init__(nama, jenisKelamin, umur)
        self.__gaji = gaji

    def get__gaji(self):
        return self.__gaji
 
class Rekening:
    def __init__(self, noRek, PIN):
        self.noRek = noRek
        self.__PIN = PIN 
    
    def set__pin(self, PIN):
        self.__PIN = PIN

p1 = Person("Aam", "Laki", 18)
p2 = Karyawan("Aam", "Laki", 18, 12121)
p3 = Rekening(111111, 123456)