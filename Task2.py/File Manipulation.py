from collections import Counter
import re
def count_words_in_file(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            text = file.read()
        words = re.findall(r'\b\w+\b', text.lower())
        word_counts = Counter(words)
        sorted_counts = sorted(word_counts.items())
        print(f"\nWord Frequency Report for '{filename}':")
        print("-" * 30)
        print(f"{'Word':<20} | {'Count':<5}")
        print("-" * 30)
        for word, count in sorted_counts:
            print(f"{word:<20} | {count:<5}")        
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found. Please check the file path.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
if __name__ == "__main__":
   count_words_in_file(r'D:\Python Development.py\Task 2.py\sample.txt')