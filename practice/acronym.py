'''
Acronym  (Week 2: loops, lists, str methods, building up a result)

Goal: turn a phrase into its acronym.

Steps:

Prompt with "Phrase: ".
Take the first letter of each word and make it uppercase.
Skip the "small" words: of, and, the, a, an (in any capitalisation).
Print the acronym.

Examples:

Portable Network Graphics  → PNG
as soon as possible        → ASAP
The Lord of the Rings      → LR
bank OF england            → BE

Structure: main() plus a function acronym(phrase) that returns the string.

Stretch: treat hyphens as word breaks too.
Complementary metal-oxide semiconductor → CMOS

Reflect: where did you store the small words, and why that data type?
'''


def main():
    phrase = input("Phrase: ")
    print(acronym(phrase))

def acronym(sentence):
    sentence = sentence.upper()
    unwatned_words = ["AND", "OF", "THE", "A", "AN"]
    words = sentence.split(" ")
    list_acronym = []
    for word in words:
        if word not in unwatned_words:
          list_acronym.append(word[0:1])
    result = "".join(list_acronym)
    return result

if __name__ == "__main__":
    main()