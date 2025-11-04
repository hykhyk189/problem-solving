from typing import List

class Solution:
    def spellchecker(self, wordlist: List[str], queries: List[str]) -> List[str]:
        ret = []
        exact_words = set(wordlist)
        case_insensitive_words = {}
        vowel_error_words = {}

        for word in wordlist:
            lower_word = word.lower()
            if lower_word not in case_insensitive_words:
                case_insensitive_words[lower_word] = word

            vowel_masked_word = except_vowels(word)
            if vowel_masked_word not in vowel_error_words:
                vowel_error_words[vowel_masked_word] = word
        
        for query in queries:
            if query in exact_words:
                ret.append(query)
            else:
                lower_query = query.lower()
                if lower_query in case_insensitive_words.keys():
                    ret.append(case_insensitive_words[lower_query])
                else:
                    vowel_masked_query = except_vowels(query)
                    if vowel_masked_query in vowel_error_words.keys():
                        ret.append(vowel_error_words[vowel_masked_query])
                    else:
                        ret.append("")
        
        return ret

        

def except_vowels(word: str) -> str:
    return ''.join('*' if c in 'aeiou' else c for c in word.lower())
