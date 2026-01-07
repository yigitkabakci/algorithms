import time
import tracemalloc
import pandas as pd
from algorithms import SortingAlgorithms
from data_generator import DataGenerator

class Analyzer:
    def __init__(self):
        # Tüm algoritmaların haritası
        self.all_algorithms = {
            "Quick Sort": SortingAlgorithms.quick_sort,
            "Heap Sort": SortingAlgorithms.heap_sort,
            "Shell Sort": SortingAlgorithms.shell_sort,
            "Merge Sort": SortingAlgorithms.merge_sort,
            "Radix Sort": SortingAlgorithms.radix_sort
        }
        
    def measure_performance(self, algo_func, data):
        """Tek bir algoritma için ölçüm yapar."""
        test_data = data[:]  # Orijinal veriyi bozma
        
        tracemalloc.start()
        start_time = time.time()
        
        try:
            algo_func(test_data)
        except RecursionError:
            tracemalloc.stop()
            return None, None
        except Exception as e:
            tracemalloc.stop()
            print(f"Hata: {e}")
            return None, None
            
        end_time = time.time()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        time_taken = end_time - start_time
        memory_used = peak / 1024  # KB cinsinden
        
        return time_taken, memory_used

    def run_selected_analysis(self, sizes, selected_algo_names):
        """
        Sadece GUI'den seçilen algoritmaları ve boyutları çalıştırır.
        """
        results = []
        
        # Projede istenen 4 veri tipi
        data_types = {
            "Random": DataGenerator.get_random_data,
            "Reverse Sorted": DataGenerator.get_reverse_sorted_data,
            "Partially Sorted": DataGenerator.get_partially_sorted_data,
            "Already Sorted": DataGenerator.get_already_sorted_data
        }
        
        for size in sizes:
            # Her boyut için 3 farklı veri tipini de oluşturuyoruz
            for dtype_name, dtype_func in data_types.items():
                data = dtype_func(size)
                
                # Sadece kullanıcının SEÇTİĞİ algoritmaları çalıştır
                for name in selected_algo_names:
                    if name in self.all_algorithms:
                        func = self.all_algorithms[name]
                        
                        # Arayüz donmasın diye konsola bilgi basalım
                        print(f"Çalışıyor: {name} | {dtype_name} | Boyut: {size}")
                        
                        time_taken, memory_used = self.measure_performance(func, data)
                        
                        if time_taken is not None:
                            results.append({
                                "Algorithm": name,
                                "Data Type": dtype_name,
                                "Size": size,
                                "Time (s)": time_taken,
                                "Memory (KB)": memory_used
                            })
                        else:
                            # Hata durumu (örn: Recursion Limit)
                            results.append({
                                "Algorithm": name,
                                "Data Type": dtype_name,
                                "Size": size,
                                "Time (s)": -1, # Grafikte hata belli olsun diye
                                "Memory (KB)": 0
                            })
                            
        return pd.DataFrame(results)