import random

class DataGenerator:
    """
    Proje isterlerine uygun veri setleri oluşturan sınıf.
    İstenen Veri Tipleri:
    1. Randomly ordered (Rastgele)
    2. Partially sorted (Kısmen sıralı)
    3. Reverse ordered (Tersten sıralı)
    """
    
    @staticmethod
    def get_random_data(size):
        # Rastgele veri seti [cite: 21]
        return [random.randint(0, size * 10) for _ in range(size)]

    @staticmethod
    def get_reverse_sorted_data(size):
        # Tersten sıralı veri seti [cite: 23]
        # Önce sıralı üretip ters çeviriyoruz
        data = list(range(size))
        data.reverse()
        return data

    @staticmethod
    def get_partially_sorted_data(size, swap_percent=0.1):
        # Kısmen sıralı veri seti [cite: 22]
        # Veri önce sıralanır, sonra %10'u rastgele karıştırılır.
        data = list(range(size))
        swap_count = int(size * swap_percent)
        
        for _ in range(swap_count):
            i = random.randint(0, size - 1)
            j = random.randint(0, size - 1)
            data[i], data[j] = data[j], data[i]
            
        return data

    @staticmethod
    def get_already_sorted_data(size):
        # Already sorted data (ascending order)
        return list(range(size))

# Test etmek için basit bir blok
if __name__ == "__main__":
    print("Random (10):", DataGenerator.get_random_data(10))
    print("Reverse (10):", DataGenerator.get_reverse_sorted_data(10))
    print("Partially (10):", DataGenerator.get_partially_sorted_data(10))
    print("Already Sorted (10):", DataGenerator.get_already_sorted_data(10))