import os

count = 0

for root, dirs, files in os.walk("dataset/RAVDESS"):
    for file in files:
        if file.endswith(".wav"):
            count += 1

print("WAV files found:", count)