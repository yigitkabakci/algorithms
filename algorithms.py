import sys

# Increasing recursion depth for large datasets (e.g., 100k elements)
sys.setrecursionlimit(200000)

class SortingAlgorithms:
    """
    A collection of sorting algorithms implemented for performance analysis.
    Each method includes Time and Space Complexity documentation.
    """
    
    # ---------------------------------------------------------
    # 1. QUICK SORT
    # ---------------------------------------------------------
    @staticmethod
    def quick_sort(arr):
        """
        Sorts the array using the Quick Sort algorithm.
        
        Algorithm: Divide and Conquer.
        
        Complexity:
            - Time (Average): O(N log N)
            - Time (Worst): O(N^2)
            - Space: O(log N) due to recursion stack.
        """
        SortingAlgorithms._quick_sort_recursive(arr, 0, len(arr) - 1)
        return arr

    @staticmethod
    def _quick_sort_recursive(arr, low, high):
        if low < high:
            pi = SortingAlgorithms._partition(arr, low, high)
            SortingAlgorithms._quick_sort_recursive(arr, low, pi - 1)
            SortingAlgorithms._quick_sort_recursive(arr, pi + 1, high)

    @staticmethod
    def _partition(arr, low, high):
        # Optimization: Select middle element as pivot to avoid O(N^2) on sorted data
        mid = (low + high) // 2
        arr[mid], arr[high] = arr[high], arr[mid]

        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1

    # ---------------------------------------------------------
    # 2. HEAP SORT
    # ---------------------------------------------------------
    @staticmethod
    def heap_sort(arr):
        """
        Sorts the array using the Heap Sort algorithm.
        
        Algorithm: Binary Heap Data Structure.
        
        Complexity:
            - Time (All Cases): O(N log N)
            - Space: O(1) (In-place sorting).
        """
        n = len(arr)

        # Build max-heap
        for i in range(n // 2 - 1, -1, -1):
            SortingAlgorithms._heapify(arr, n, i)

        # Extract elements one by one
        for i in range(n - 1, 0, -1):
            arr[i], arr[0] = arr[0], arr[i]  # Swap root to end
            SortingAlgorithms._heapify(arr, i, 0)
        return arr

    @staticmethod
    def _heapify(arr, n, i):
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2

        if l < n and arr[l] > arr[largest]:
            largest = l

        if r < n and arr[r] > arr[largest]:
            largest = r

        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            SortingAlgorithms._heapify(arr, n, largest)

    # ---------------------------------------------------------
    # 3. SHELL SORT
    # ---------------------------------------------------------
    @staticmethod
    def shell_sort(arr):
        """
        Sorts the array using the Shell Sort algorithm.
        
        Algorithm: Generalized Insertion Sort with gaps.
        
        Complexity:
            - Time (Best): O(N log N)
            - Time (Worst): O(N^2) (Depends on gap sequence, typically N/2^k)
            - Space: O(1) (In-place sorting).
        """
        n = len(arr)
        gap = n // 2

        while gap > 0:
            for i in range(gap, n):
                temp = arr[i]
                j = i
                while j >= gap and arr[j - gap] > temp:
                    arr[j] = arr[j - gap]
                    j -= gap
                arr[j] = temp
            gap //= 2
        return arr

    # ---------------------------------------------------------
    # 4. MERGE SORT
    # ---------------------------------------------------------
    @staticmethod
    def merge_sort(arr):
        """
        Sorts the array using the Merge Sort algorithm.
        
        Algorithm: Divide and Conquer.
        
        Complexity:
            - Time (All Cases): O(N log N)
            - Space: O(N) (Requires auxiliary arrays for merging).
        """
        if len(arr) > 1:
            mid = len(arr) // 2
            L = arr[:mid]
            R = arr[mid:]

            SortingAlgorithms.merge_sort(L)
            SortingAlgorithms.merge_sort(R)

            i = j = k = 0

            while i < len(L) and j < len(R):
                if L[i] < R[j]:
                    arr[k] = L[i]
                    i += 1
                else:
                    arr[k] = R[j]
                    j += 1
                k += 1

            while i < len(L):
                arr[k] = L[i]
                i += 1
                k += 1

            while j < len(R):
                arr[k] = R[j]
                j += 1
                k += 1
        return arr

    # ---------------------------------------------------------
    # 5. RADIX SORT
    # ---------------------------------------------------------
    @staticmethod
    def radix_sort(arr):
        """
        Sorts the array using the Radix Sort algorithm (LSD).
        
        Algorithm: Non-comparative integer sorting.
        
        Complexity:
            - Time: O(d * (N + k)) where d is max digits, k is base (10).
            - Space: O(N + k) for output and count arrays.
        """
        if not arr:
            return arr

        negatives = [x for x in arr if x < 0]
        positives = [x for x in arr if x >= 0]

        if positives:
            SortingAlgorithms._radix_sort_core(positives)

        if negatives:
            negatives = [-x for x in negatives]
            SortingAlgorithms._radix_sort_core(negatives)
            negatives = [-x for x in reversed(negatives)]

        arr[:] = negatives + positives
        return arr

    @staticmethod
    def _radix_sort_core(arr):
        max1 = max(arr)
        exp = 1
        while max1 // exp > 0:
            SortingAlgorithms._counting_sort_for_radix(arr, exp)
            exp *= 10

    @staticmethod
    def _counting_sort_for_radix(arr, exp):
        n = len(arr)
        output = [0] * n
        count = [0] * 10

        for i in range(0, n):
            index = arr[i] // exp
            count[index % 10] += 1

        for i in range(1, 10):
            count[i] += count[i - 1]

        i = n - 1
        while i >= 0:
            index = arr[i] // exp
            output[count[index % 10] - 1] = arr[i]
            count[index % 10] -= 1
            i -= 1

        for i in range(0, n):
            arr[i] = output[i]