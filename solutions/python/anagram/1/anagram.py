def find_anagrams(word, candidates):
    anagram_list = []

    for candidate in candidates:
        if is_anagram(word, candidate):
            anagram_list.append(candidate)

    return anagram_list


def is_anagram(word1, word2):

    word1_lower = word1.lower().strip()
    word2_lower = word2.lower().strip()

    if len(word1_lower) != len(word2_lower):
        return False

    if word1_lower == word2_lower:
        return False

    word1_counts = {}
    word2_counts = {}

    for char1, char2 in zip(word1_lower, word2_lower):
        word1_counts[char1] = word1_counts.get(char1, 0) + 1
        word2_counts[char2] = word2_counts.get(char2, 0) + 1

    return word1_counts == word2_counts
