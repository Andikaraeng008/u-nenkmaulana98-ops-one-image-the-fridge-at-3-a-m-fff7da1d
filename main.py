import os
import shutil

# Yogurt Spa Night: three yogurt cups with cucumber slices over their
# eyes soak in a bowl of ice while a strawberry fans them with lettuce.
# The pre-rendered PNG is 1024x1024, 391,277 bytes, under the 1 MiB gate.
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
os.makedirs("/output", exist_ok=True)
shutil.copyfile(src, "/output/entry.png")
