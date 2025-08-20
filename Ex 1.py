# 1. Write a Python program to calculate the length of a string.
s = input("Nhập chuỗi: ")
print("Độ dài chuỗi:", len(s))
# 2. Write a Python program to count the number of characters (character frequency) in a string.
s = "google.com"
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1
print(freq)
# 3. Write a Python program to get a string made of the first 2 and last 2 characters of a given
s = "w3resource"
print("" if len(s) < 2 else s[:2] + s[-2:])   # Expected: w3ce

s = "w3"
print("" if len(s) < 2 else s[:2] + s[-2:])   # Expected: w3w3

s = "w"
print("" if len(s) < 2 else s[:2] + s[-2:])   # Expected: "" (chuỗi rỗng)
# 4. Write a Python program to get a string from a given string where all occurrences of its first char have been changed to '$', except the first char itself.
s = "restart"
print(s[0] + s[1:].replace(s[0], "$"))
# 5. Write a Python program to get a single string from two given strings, separated by a space and swap the first two characters of each string.
s1 = "abc"
s2 = "xyz"
print(s2[:2] + s1[2:], s1[:2] + s2[2:])
# 6. Write a Python program to add 'ing' at the end of a given string (length should be at least 3). If the given string already ends with 'ing', add 'ly' instead. If the string length of the given string is less than 3, leave it unchanged.
# Sample String : 'abc'
# Expected Result : 'abcing'
# Sample String : 'string'
# Expected Result : 'stringly'
s = "abc"
print(s if len(s) < 3 else (s + "ly" if s.endswith("ing") else s + "ing"))

s = "string"
print(s if len(s) < 3 else (s + "ly" if s.endswith("ing") else s + "ing"))
# 8. Write a Python function that takes a list of words and return the longest word and the length of the longest one.
# Sample Output:
# Longest word: Exercises
# Length of the longest word: 9
words = ["Exercises", "Python", "Longest"]
longest = max(words, key=len)
print("Longest word:", longest)
print("Length of the longest word:", len(longest))
# 10. Write a Python program to change a given string to a newly string where the first and last chars have been exchanged.
s = "abcd"
print(s[-1] + s[1:-1] + s[0])
# 12. Write a Python program to count the occurrences of each word in a given sentence
s = "the quick brown fox jumps over the lazy dog"
words = s.split()
freq = {}
for w in words:
    freq[w] = freq.get(w, 0) + 1
print(freq)
# 13. Write a Python script that takes input from the user and displays that input back in upper and lower cases
s = input("Nhập chuỗi: ")
print(s.upper())
print(s.lower())
# 14. Write a Python program that accepts a comma-separated sequence of words as input and prints the distinct words in sorted form (alphanumerically).
# Sample Words : red, white, black, red, green, black
# Expected Result : black, green, red, white,red
s = "red, white, black, red, green, black"
words = [w.strip() for w in s.split(",")]
unique_words = sorted(set(words))
print(",".join(unique_words))
# 17. Write a Python function to get a string made of 4 copies of the last two characters of a
# Sample function and result :
# insert_end('Python') -> onononon
# insert_end('Exercises') -> eseseses
s = "Python"
print(s[-2:] * 4)
s = "Exercises"
print(s[-2:] * 4)
# 18. Write a Python function to get a string made of the first three characters of a specified string.
# If the length of the string is less than 3, return the original string.
# Sample function and result :
# first_three('ipy') -> ipy
# first_three(' python') -> pyt
s = "ipy"
if len(s) < 3:
    print(s)
else:
    print(s[:3])
s = "python"
if len(s) < 3:
    print(s)
else:
    print(s[:3])
# 20. Write a Python function to reverse a string if its length is a multiple of 4
def reverse_string(s):
    if len(s) % 4 == 0:
        return s[::-1]
    else:
        return s
print(reverse_string("abcd"))
print(reverse_string("abcdefgh"))
print(reverse_string("abc"))
# 21. Write a Python function to convert a given string to all uppercase if it contains at least 2 uppercase characters in the first 4 characters.
def to_uppercase(s):
    count = sum(1 for ch in s[:4] if ch.isupper())  # đếm chữ hoa trong 4 ký tự đầu
    if count >= 2:
      return s.upper()
    return s
print(to_uppercase("PyThon"))
print(to_uppercase("PythOn"))
# 22.Write a Python program to sort a string lexicographically
def sort_string(s):
    return "".join(sorted(s))
print(sort_string("python"))
print(sort_string("w3resource"))
# 24. Write a Python program to check whether a string starts with specified characters
s = "w3resource"
print(s.startswith("w3"))
print(s.startswith("res"))
# 26. Write a Python program to display formatted text (width=50) as output
sample_text = "ASP001"
print(sample_text.center(50))
# 28. Write a Python program to add prefix text to all of the lines in a string
def add_prefix_to_lines(text, prefix):
    lines = text.splitlines()
    new_lines = [prefix + line for line in lines]
    return "\n".join(new_lines)
sample_text = """Đây là dòng một.
Đây là dòng hai.
Đây là dòng ba."""
print("Văn bản gốc:")
print(sample_text)
print("\nSau khi thêm tiền tố:")
print(add_prefix_to_lines(sample_text, ">>> "))
# 30. Write a Python program to print the following numbers up to 2 decimal places.
num = 12.34567
print(f"Số với 2 chữ số thập phân: {num:.2f}")
# 31. Write a Python program to print the following numbers up to 2 decimal places with a sign.
num1 = 12.34567
num2 = -12.34567
print(f"{num1:+.2f}")
print(f"{num2:+.2f}")
# 32. Write a Python program to print the following positive and negative numbers with no decimal places.
num1 = 25.678
num2 = -25.678
print(f"{num1:.0f}")
print(f"{num2:.0f}")
# 33. Write a Python program to print the following integers with zeros to the left of the specified width.
num = 42
print(f"{num:05d}")  # chiều rộng 5
print(f"{num:08d}")  # chiều rộng 8
# 34. Write a Python program to print the following integers with '*' to the right of the specified width.
num = 42
# chiều rộng 6, thêm '*' ở bên phải
print(f"{num:<6d}".replace(" ", "*"))
# chiều rộng 10
print(f"{num:<10d}".replace(" ", "*"))
# 35. Write a Python program to display a number with a comma separator
num = 1234567890
print(f"{num:,}")
# 36. Write a Python program to format a number with a percentage.
num = 0.756
print(f"{num:.2%}")
# 37. Write a Python program to display a number in left, right, and center aligned with a width of
num = 123
print(f"{num:<10}")   # căn trái
print(f"{num:>10}")   # căn phải
print(f"{num:^10}")   # căn giữa
# 38. Write a Python program to count occurrences of a substring in a string.
text = "Trái cam ngọt hơn trái táo, nhưng trái xoài cũng rất ngon"
print("Số lần xuất hiện từ 'trái':", text.count("trái"))
# 39. Write a Python program to reverse a string.
text = "Python"
print(text[::-1])
# 40. Write a Python program to reverse words in a string.
text = "Python is fun"
print(" ".join(text.split()[::-1]))
# 41. Write a Python program to strip a set of characters from a string.
def strip_chars(string, chars):
    return "".join(c for c in string if c not in chars)
print()
print("Original string:")
print("I can do it")
print("After stripping a, e, i, o, u")
print(strip_chars("I can do it","aeiou"))
print()
# 42. Write a Python program to count repeated characters in a string.
# Sample string: 'thequickbrownfoxjumpsoverthelazydog'
# Expected output :
# o 4
# e 3
# u 2
# h 2
# r 2
# t 2
import collections
string = 'thequickbrownfoxjumpsoverthelazydog'
d = collections.defaultdict(int)
for char in string:
    d[char] += 1
for char in sorted(d,key=d.get, reverse=True):
    if d[char] > 1:
        print('%s %d' % (char, d[char]))
# 43. Write a Python program to print the square and cube symbols in the area of a rectangle and
# the volume of a cylinder.
# Sample output:
# The area of the rectangle is 1256.66cm2
# The volume of the cylinder is 1254.725cm3
area = 1256.66
volume = 1254.725
decimals = 2
print("The area of the rectangle is {0:.{1}f}cm\u00b2".format(area, decimals))
decimals = 3
print("The volume of the cylinder is {0:.{1}f}cm\u00b3".format(volume, decimals))
# 44. Write a Python program to print the index of a character in a string.
# Sample string: w3resource
# Expected output:
# Current character w position at 0
# Current character 3 position at 1
# Current character r position at 2
# - - - - - - - - - - - - - - - - - - - - - - - - -
# Current character c position at 8
# Current character e position at 9
string = "w3resource"
for index, char in enumerate(string):
    print("current character", char, "position at", index)
# 45. Write a Python program to check whether a string contains all letters of the alphabet.
import string
alphabet = set(string.ascii_letters)
input_string = 'The quick brow fox jump over the lazy dog'
print(set(input_string.lower()) >= alphabet)
input_string = 'The quick brow fox jump over the lazy cat'
print(set(input_string.lower()) >= alphabet)
# 46. Write a Python program to convert a given string into a list of words.
# Sample Output:
# ['The', 'quick', 'brown', 'fox', 'jumps', 'over', 'the', 'lazy', 'dog.']
# ['The', 'quick', 'brown', 'fox', 'jumps', 'over', 'the', 'lazy', 'dog.']
text = "The quick brown fox jumps over the lazy dog."
words = text.split()
print(words)
# 47. Write a Python program to lowercase the first n characters in a string.
text = "HELLO World"
n = 5
result = text[:n].lower() + text[n:]
print(result)
# 48. Write a Python program to swap commas and dots in a string.
# Sample string: "32.054,23"
# Expected Output: "32,054.23"
text = "32.054,23"
result = text.maketrans(".,", ",.")
print(text.translate(result))
# 50. Write a Python program to split a string on the last occurrence of the delimiter.
text = "one-two-three-four"
parts = text.rsplit("-", 1)
print(parts)
# 57.Write a Python program to remove spaces from a given string.
text = "  Hello   World  Python  "
result = text.replace(" ", "")
print("String without spaces:", result)
# 58. Write a Python program to move spaces to the front of a given string.
text = "move spaces to front"
spaces = text.count(" ")
no_space = text.replace(" ", "")
result = " " * spaces + no_space
print("Result:", result)
# 59. Write a Python program to find the maximum number of characters in a given string.
from collections import Counter
text = "successes"
counter = Counter(text)
max_char = max(counter, key=counter.get)
print("Character with max frequency:", max_char, "->", counter[max_char])
# 61. Write a Python program to remove duplicate characters from a given string.
text = "programming"
result = ""
for char in text:
    if char not in result:
        result += char
print("String after removing duplicates:", result)
# 62. Write a Python program to compute the sum of the digits in a given string.
text = "abc123xyz45"
total = sum(int(ch) for ch in text if ch.isdigit())
print("Sum of digits:", total)
# 63. Write a Python program to remove leading zeros from an IP address.
ip = "192.168.001.010"
parts = ip.split(".")
clean_ip = ".".join(str(int(p)) for p in parts)
print("IP after removing leading zeros:", clean_ip)
# 64. Write a Python program to find the maximum length of consecutive 0's in a given binary string.
def max_consecutive_zeros(binary_str):
    return max(map(len, binary_str.split('1')))
# 65. Write a Python program to find all the common characters in lexicographical order from two given lower case strings. If there are no similar letters print "No common characters".
def common_characters(s1, s2):
    common = sorted(set(s1) & set(s2))
    if common:
        return ''.join(common)
    else:
        return "No common characters"
# 66. Write a Python program to make two given strings (lower case, may or may not be of the same length) anagrams without removing any characters from any of the strings.
from collections import Counter
def make_anagrams(s1, s2):
    c1, c2 = Counter(s1), Counter(s2)
    result = ''
    for ch in set(s1 + s2):
        result += ch * max(c1[ch], c2[ch])
    return result
# 67. Write a Python program to remove all consecutive duplicates of a given string.
def remove_consecutive_duplicates(s):
    result = s[0]
    for ch in s[1:]:
        if ch != result[-1]:
            result += ch
    return result
# 68. Write a Python program to generate two strings from a given string. For the first string, use the characters that occur only once, and for the second, use the characters that occur multiple times in the said string
from collections import Counter
def split_unique_duplicate(s):
    counts = Counter(s)
    unique_chars = ''.join([ch for ch in s if counts[ch] == 1])
    duplicate_chars = ''.join(sorted(set([ch for ch in s if counts[ch] > 1])))
    return unique_chars, duplicate_chars
