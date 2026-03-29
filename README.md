# Gizemli Modül (Mystery Module)

Bu modül, ikinci dereceden denklemleri çözmek için matematiksel bir yardımcı fonksiyon sağlar.

## Genel Bakış

`mystery_module.py` dosyası, aşağıdaki formdaki ikinci dereceden bir denklemin köklerini hesaplayan tek bir `fn_x` fonksiyonu içerir:
$$ax^2 + bx + c = 0$$

$x$ değerlerini bulmak için standart ikinci dereceden denklem kök bulma formülünü (diskriminant yöntemi) kullanır.

## Fonksiyon: `fn_x(a, b, c)`

### Parametreler

- `a` (float/int): $x^2$'li terimin katsayısı. Sıfır olmamalıdır.
- `b` (float/int): $x$'li terimin katsayısı.
- `c` (float/int): Sabit terim.

### Dönüş Değeri

- `tuple`: Kökler gerçel (reel) sayıysa, denklemin iki kökünü içeren bir demet (tuple), `(x1, x2)`.
- `None`: Eğer diskriminant ($b^2 - 4ac$) sıfırdan küçükse, yani denklemin gerçel kökü yoksa (sadece karmaşık kökleri varsa) `None` döner.

### Örnek Kullanım

```python
from mystery_module import fn_x

# x^2 - 5x + 6 = 0 denklemini çöz
roots = fn_x(1, -5, 6)
print(roots)  # Çıktı: (3.0, 2.0)

# x^2 + x + 1 = 0 denklemini çöz (Gerçel kök yok)
roots = fn_x(1, 1, 1)
print(roots)  # Çıktı: None
```
