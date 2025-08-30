# rules.py
from itertools import product

def simple_substitutions(word: str):
    subs = {'a':'@','o':'0','i':'1','e':'3','s':'$','t':'7'}
    results = set()
    results.add(word)
    # single-letter substitution examples
    for i,ch in enumerate(word):
        low = ch.lower()
        if low in subs:
            results.add(word[:i] + subs[low] + word[i+1:])
    # capitalize
    results.add(word.capitalize())
    results.add(word.upper())
    # suffixes/prefixes
    for suf in ('123','2024','!','01'):
        results.add(word + suf)
        results.add(suf + word)
    return sorted(results)

def generate_variants(base_word: str, max_comb=50):
    """Return a bounded list of variants (to keep this safe & small)."""
    variants = set(simple_substitutions(base_word))
    # combine capitalization + a couple suffixes (keeps output small)
    for v in list(variants):
        variants.update({v.capitalize() + '1', v + '99'})
    # return at most max_comb entries
    return list(sorted(variants))[:max_comb]
