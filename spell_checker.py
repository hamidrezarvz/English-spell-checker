from wordfreq import top_n_list, zipf_frequency

def load_dictionary(n=50000):
    return set(top_n_list("en", n))
QWERTY_NEIGHBORS = {
    'q': set('was'), 'w': set('qes'), 'e': set('wrsd'), 'r': set('etdf'),
    't': set('ryfgh'), 'y': set('tughj'), 'u': set('yihjk'),
    'i': set('uojkl'), 'o': set('ipkl'), 'p': set('ol'),
    'a': set('qwsz'), 's': set('weadxz'), 'd': set('ersfcx'),
    'f': set('rtdgvc'), 'g': set('tyfhbv'), 'h': set('yugjnb'),
    'j': set('uihkmn'), 'k': set('iojlm'), 'l': set('opk'),
    'z': set('asx'), 'x': set('zsdc'), 'c': set('xdfv'),
    'v': set('cfgb'), 'b': set('vghn'), 'n': set('bhjm'),
    'm': set('njk')
}
def substitution_cost(a, b):
    if a == b:
        return 0
    if a in QWERTY_NEIGHBORS and b in QWERTY_NEIGHBORS[a]:
        return 0.5  
    return 2
def weighted_distance(w1, w2, length_penalty=1):  
    L = min(len(w1), len(w2))
    dist = 0
    for i in range(L):
        dist += substitution_cost(w1[i], w2[i])
    dist += abs(len(w1) - len(w2)) * length_penalty
    return dist
def candidate_words(word, dictionary):
    same_len = [w for w in dictionary if len(w) == len(word)]
    if same_len:
        return same_len
    return [w for w in dictionary if abs(len(w) - len(word)) <= 2]
def spell_check(word, dictionary):
    word = word.lower()
    word = ''.join(c for c in word if c.isalpha())
    if not word:
        return None
    candidates = candidate_words(word, dictionary)
    best_word = None
    best_score = float("inf")
    for c in candidates:
        d = weighted_distance(word, c)
        if d < best_score:
            best_score = d
            best_word = c
        elif d == best_score:
            if zipf_frequency(c, "en") > zipf_frequency(best_word, "en"):
                best_word = c
    return best_word
if __name__ == "__main__":
    dictionary = load_dictionary(50000)
    print("QWERTY Spell Checker (English)")
    print("Type 'exit' to quit\n")
    while True:
        user_word = input("Enter a word: ").strip()
        if user_word.lower() == "exit":
            break
        result = spell_check(user_word, dictionary)
        if result:
            print("Suggested correction:", result)
        else:
            print("No suggestion found")
