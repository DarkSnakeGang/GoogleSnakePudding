import urllib.request
import os

if not os.path.exists("MoreMenuMod.js"):
    url = "https://raw.githubusercontent.com/DarkSnakeGang/GoogleSnakeCustomMenuStuff/v14/modloadercode.js"
    urllib.request.urlretrieve(url, "MoreMenuMod.js")

if not os.path.exists("VisibilityMod.js"):
    url = "https://raw.githubusercontent.com/DarkSnakeGang/GoogleSnakeDeleteStuffMod/v14/VisibilityInit.js"
    urllib.request.urlretrieve(url, "VisibilityMod.js")

mpm_file = open("MorePudding.js", "w", encoding="utf-8")
mpm_combo = open("MorePuddingInit.js", encoding="utf-8")
mm_file = open("MoreMenuMod.js", encoding="utf-8")
pudding = open("PuddingMod.js", encoding="utf-8")
visi_file = open("VisibilityMod.js", encoding="utf-8")
pause_file = open("PauseGameMod.js", encoding="utf-8")

visi = visi_file.read()
visi_file.close()
# Silence Canvas2D getImageData / readback warning on the shadow scratch context.
visi = visi.replace(
    "document.createElement('canvas').getContext('2d')",
    "document.createElement('canvas').getContext('2d', { willReadFrequently: true })",
)
# Visibility still hotlinks the empty mines tile; embed it like the other Pudding assets.
visi = visi.replace(
    "https://i.postimg.cc/LhKWc2Wb/Empty.png",
    "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAUAAAAFCAYAAACNbyblAAABhmlDQ1BJQ0MgcHJvZmlsZQAAKJF9kT1Iw0AcxV9TpaIVQQuKOGSoThZEpQguUsUiWChthVYdTC79giYNSYqLo+BacPBjserg4qyrg6sgCH6AuLo4KbpIif9LCi1iPTjux7t7j7t3gFArMdXsmABUzTIS0YiYzqyKvlf0YBD9CGNWYqYeSy6m0HZ83cPD17sQz2p/7s/Rq2RNBnhE4jmmGxbxBnF409I57xMHWEFSiM+Jxw26IPEj12WX3zjnHRZ4ZsBIJeaJA8RivoXlFmYFQyWeJg4qqkb5QtplhfMWZ7VUYY178hf6s9pKkus0RxDFEmKIQ4SMCooowUKIVo0UEwnaj7TxDzv+OLlkchXByLGAMlRIjh/8D353a+amJt0kfwTofLHtj1HAtwvUq7b9fWzb9RPA+wxcaU1/uQbMfJJebWrBI6BvG7i4bmryHnC5Aww96ZIhOZKXppDLAe9n9E0ZYOAW6F5ze2vs4/QBSFFXyzfAwSEwlqfs9Tbv7mrt7d8zjf5+AC37cvLA+Sj8AAAABmJLR0QA5AADAAO/WDWDAAAACXBIWXMAAC4jAAAuIwF4pT92AAAAB3RJTUUH5wsXEjcmICONegAAABl0RVh0Q29tbWVudABDcmVhdGVkIHdpdGggR0lNUFeBDhcAAAAMSURBVAjXY2CgEwAAAGkAAcAd8vgAAAAASUVORK5CYII=",
)

# Keep the downloaded Visibility copy in sync so check_postimg.py stays clean.
with open("VisibilityMod.js", "w", encoding="utf-8") as visi_out:
    visi_out.write(visi)

def write_part(dst, text):
    dst.write(text)
    if text and not text.endswith("\n"):
        dst.write("\n")

write_part(mpm_file, pudding.read())
write_part(mpm_file, mm_file.read())
write_part(mpm_file, visi)
write_part(mpm_file, mpm_combo.read())
pudding.close()
mm_file.close()
mpm_combo.close()
mpm_file.close()
pause_file.close()
