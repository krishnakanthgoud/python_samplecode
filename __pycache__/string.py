import re
krishna = "my name is krishnakanth goud. I am krishnakanth at vizag , krishnakanth is good boy"
pattern = r"krishnakanth"
replace = "rahul"
rahul = re.sub("pattern","replace","krishna")
print("About me:", rahul)