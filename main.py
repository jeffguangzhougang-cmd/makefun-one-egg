import os
text = "One egg, three textures: jammy yolk, chili-crisp lacy edges, scallion egg-white cloud on avocado sourdough, finished with pickled shallots and black-vinegar honey."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)
