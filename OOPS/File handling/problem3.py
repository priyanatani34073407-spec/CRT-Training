"""Word Frequency Analyzer

A company wants to analyze the text. 
1. Reads contents from data.txt
2. Counts the frequency of each word
3. Displays the most repeated word(s)
4. Handles file and other exceptions
"""
def count_words():
    try:
        with open("data.txt", "r") as file:
            data = file.read().lower()
            words = data.split()
        freq = {}
        for word in words:
            if word in freq:
                freq[word] += 1
            else:
                freq[word] = 1
        print("Word Frequencies:")
        for word, count in freq.items():
            print(word, ":", count)
        max_count = max(freq.values())
        print("\nMost Repeated Word(s):")
        for word, count in freq.items():
            if count == max_count:
                print(word, "-", count, "times")
    except FileNotFoundError:
        print("data.txt file not found")
    except Exception as e:
        print("Error:", e)
count_words()
#or
'''
class WordAnalyzer:   
    def analyzer(self):
        try:
            with open("data.txt", "r") as file:
                content = file.read().lower()
                words = content.split()
                freq = {}
                for word in words:
                    if word in freq:
                        freq[word] += 1
                    else:
                        freq[word] = 1
                print("Word Frequencies:")
                for word, count in freq.items():
                    print(word, ":", count)
                max_count = max(freq.values())
                print("\nMost Repeated Word(s):")
                for word, count in freq.items():
                    if count == max_count:
                        print(word, "-", count, "times")
        except FileNotFoundError:
            print("File not found")
        except Exception as e:
            print("Error:", e)
obj = WordAnalyzer()
obj.analyzer()
'''
