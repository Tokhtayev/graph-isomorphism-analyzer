[README (1).md](https://github.com/user-attachments/files/36280722/README.1.md)
# Graph Isomorphism Analyzer

Algoritmlarni loyihalash fani uchun Python konsol dasturi. Ikkita oddiy, yo‘naltirilmagan grafni qo‘shnilik matritsalari orqali taqqoslaydi.

## Ishga tushirish

Python 3.10+ kerak.

```bash
pip install -r requirements.txt
python main.py
```

## Namuna kiritish

```text
3
0 1 0
1 0 1
0 1 0
3
0 0 1
0 0 1
1 1 0
```

Natija: IZOMORF — True. Moslik: [0, 2, 1].

## Algoritmlar

- Invariantlar: tugunlar, qirralar, darajalar, komponentalar o‘lchami.
- Brute Force: barcha permutatsiyalar; O(n! × n²).
- Backtracking: daraja va oldingi qirralarni tekshiradi.
- VF2: NetworkX GraphMatcher orqali haqiqiy VF2 algoritmi.
- 1-WL: umumiy rang lug‘ati yordamida iterativ ranglash. O‘tish izomorflikni isbotlamaydi.
- Yakuniy tekshiruv: biyeksiya va barcha matritsa elementlari.

Taqqoslash uchun algoritmlar filtr natijasidan qat’i nazar mustaqil bajariladi. Aniq algoritmlar natijalari bir xil bo‘lishi kerak. Brute Force 8 tugundan katta graflarda o'tkazib yuboriladi; bu False degani emas. Kiritish 1–20 tugun bilan cheklangan. Backtracking va VF2 murakkab graflarda uzoq ishlashi mumkin.
