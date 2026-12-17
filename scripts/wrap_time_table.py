import os

p = r"c:\Users\Ali Raza Bhatti\Desktop\AuraToolKit 360\converter\time-converter\index.html"
with open(p, "r", encoding="utf-8") as f:
    c = f.read()

c = c.replace(
    '            <table class="ref-table">',
    '            <div style="overflow-x:auto; margin-top:1rem;">\n            <table class="ref-table" style="margin-top:0;">'
)
c = c.replace(
    '            </table>',
    '            </table>\n            </div>'
)

with open(p, "w", encoding="utf-8") as f:
    f.write(c)
print("Updated time-converter table wrapper successfully.")
