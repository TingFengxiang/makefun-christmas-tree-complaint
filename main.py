"""One Line: The Christmas Tree's Complaint on Christmas Morning (154 of 200 characters)."""
import os

tree_line = "I've held a crooked star, 200 lights and a cat since December 1st, my water bowl is dry, and now you're photographing the presents like they did the work."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as out:
    out.write(tree_line + "\n")
print(tree_line)
