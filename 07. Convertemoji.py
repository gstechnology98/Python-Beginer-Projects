import demoji
# demoji.download_codes()

text = "Good morning! ☀️🌸"
a1 = demoji.replace(text,"&! ")
print(a1)

text = "Happy birthday! 🎂🎈"
a1 = demoji.replace_with_desc(text)
print(a1)


import demoji
text = "Good morning ☀️😊"
emojis = demoji.findall(text)
print(emojis)

import demoji

text = "Welcome to the party! 🎉🥳"
a1 = demoji.replace(text, "")
print(a1)