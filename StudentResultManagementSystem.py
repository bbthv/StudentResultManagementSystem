import time

class Student:
    def __init__(self, studentID, name, marks, course):
        self.studentID = studentID
        self.name = name
        self.marks = marks
        self.course = course

class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hashFunction(self, key):
        return key % self.size

    def insertStudent(self, student):
        index = self.hashFunction(student.studentID)
        self.table[index].append(student)

    def getAllStudents(self):
        all_students = []
        for bucket in self.table:
            for student in bucket:
                all_students.append(student)
        return all_students


def sequentialSearch(studentList, roll):
    for student in studentList:
        if student.studentID == roll:
            return student
    return None


def binarySearch(sortedList, roll):
    low = 0
    high = len(sortedList) - 1

    while low <= high:
        mid = (low + high) // 2
        if sortedList[mid].studentID == roll:
            return sortedList[mid]
        elif sortedList[mid].studentID < roll:
            low = mid + 1
        else:
            high = mid - 1
    return None


def heapify(arr, n, i):
    largest = i
    left = 2*i + 1
    right = 2*i + 2

    if left < n and arr[left].marks > arr[largest].marks:
        largest = left
    if right < n and arr[right].marks > arr[largest].marks:
        largest = right
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

def heapSort(arr):
    n = len(arr)
    for i in range(n//2 - 1, -1, -1):
        heapify(arr, n, i)
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        heapify(arr, i, 0)


def partition(arr, low, high):
    pivot = arr[high].marks
    i = low - 1
    for j in range(low, high):
        if arr[j].marks <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i+1], arr[high] = arr[high], arr[i+1]
    return i + 1

def quickSort(arr, low, high):
    if low < high:
        p = partition(arr, low, high)
        quickSort(arr, low, p - 1)
        quickSort(arr, p + 1, high)


def countingSort(arr, exp):
    output = [None] * len(arr)
    count = [0] * 10

    for student in arr:
        index = student.studentID // exp
        count[index % 10] += 1

    for i in range(1, 10):
        count[i] += count[i - 1]

    for student in reversed(arr):
        index = student.studentID // exp
        output[count[index % 10] - 1] = student
        count[index % 10] -= 1

    return output

def radixSort(arr):
    if not arr:
        return arr

    maxRoll = max(student.studentID for student in arr)
    exp = 1

    while maxRoll // exp > 0:
        arr = countingSort(arr, exp)
        exp *= 10

    return arr


def measurePerformance(sortFunc, arr):
    data = arr.copy()
    start = time.time()
    sortFunc(data)
    end = time.time()
    return end - start



if __name__ == "__main__":
    print("\n------ Student Result Management System ------")

    table = HashTable()

    # Add sample students
    s1 = Student(101, "Sneha", 85, "Data Science")
    s2 = Student(104, "Rahul", 90, "AI")
    s3 = Student(103, "Nikita", 88, "ML")
    s4 = Student(102, "Aditya", 75, "DSA")

    table.insertStudent(s1)
    table.insertStudent(s2)
    table.insertStudent(s3)
    table.insertStudent(s4)

    all_students = table.getAllStudents()

    print("\nSEQUENTIAL SEARCH:")
    found = sequentialSearch(all_students, 103)
    if found:
        print("Found:", found.name, found.marks)

    print("\nSORTING BY MARKS USING HEAP SORT:")
    heap_sorted = all_students.copy()
    heapSort(heap_sorted)
    for s in heap_sorted:
        print(s.studentID, s.marks)

    print("\nSORTING BY MARKS USING QUICK SORT:")
    quick_sorted = all_students.copy()
    quickSort(quick_sorted, 0, len(quick_sorted)-1)
    for s in quick_sorted:
        print(s.studentID, s.marks)

    print("\nSORTING ROLL NUMBERS USING RADIX SORT:")
    roll_sorted = radixSort(all_students)
    for s in roll_sorted:
        print(s.studentID)

    print("\nPERFORMANCE COMPARISON:")
    print("Heap Sort:", measurePerformance(heapSort, all_students), "sec")
    print("Quick Sort:", measurePerformance(lambda arr: quickSort(arr, 0, len(arr)-1), all_students), "sec")
