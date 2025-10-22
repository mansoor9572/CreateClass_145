class persegipanjang:
    def __init__(self, panjang, lebar):
        self.panjang = panjang
        self.lebar = lebar
    
    def keliling(self):
        return 2 * (self.panjang + self.lebar)
    
    def luas(self):
        return self.panjang * self.lebar  # Fixed: area = panjang * lebar
    
    def __str__(self):
        return f"persegi panjang, panjang {self.panjang}cm dan lebar {self.lebar}cm"

try:
    panjang_input = int(input("masukan panjang (cm): "))
    lebar_input = int(input("masukan lebar (cm): "))  # Added space
    pp = persegipanjang(panjang_input, lebar_input)
    print("keliling :", pp.keliling(), "cm")
    print("luas :", pp.luas(), "cm2")
except ValueError:
    print("input harus berupa angka")  # Fixed typo


