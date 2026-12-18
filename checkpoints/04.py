import re


def words(text):
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    return {word for word in tokens if len(word) >= 4}


question = "How did we fix the preview port conflict?"
print(sorted(words(question)))
