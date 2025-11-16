#Даны две строки needle и haystack. Верните индекс первого вхождения needle в haystack или -1 если needle не является частью haystack.
#Пример 1:
#Ввод: haystack = «sadbutsad», needle = «sad»
#Вывод: 0
#Пояснение: «sad» встречается по индексам 0 и 6. 
#Первое вхождение находится по индексу 0, поэтому мы возвращаем 0.
#Пример 2:
#Входные данные: стог сена = «leetcode», иголка = «leeto»
#Выходные данные: -1
#Пояснение: «leeto» не встречается в «leetcode», поэтому мы возвращаем -1.

 class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        n = len(haystack)
        m = len(needle)
        if m == 0:
            return 0
        for i in range(n - m + 1):
            if haystack[i:i+m] == needle:
                return i
        
        return -1