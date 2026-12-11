"""
Craft notes: excuse jokes work when the excuse has its own
internal logic that escalates. Studying examples, blaming an
object that then negotiates is funnier than blaming traffic.
Unionizing the alarm clock gives it demands, and the snooze
button becomes the management it bargains with — two beats,
no wasted words, well inside the tight character cap.
"""
import os

# Craft note: the snooze button as management completes the bit.
ENTRY = "Sorry — my alarm clock unionized, demanded weekends, and spent the morning negotiating with the snooze button."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
