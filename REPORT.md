# Həftə 1 Hesabatı (ID: 2026201188)

**Data:** sales_2026201188.csv, 807 772 sətir, 34.9 MB (onluq MB).

## (a) Ən səmərəli format
| Format | Ölçü (MB) | Yazma (s) | Tam oxu (s) | Yalnız amount (s) |
|---|---|---|---|---|
| CSV | 34.9 | - | - | - |
| JSONL | 74.8 | 1.755 | 3.349 | 2.884 |
| Parquet snappy | 6.6 | 0.226 | 0.037 | 0.008 |
| Parquet zstd | 4.1 | 0.257 | 0.036 | 0.010 |

Ən səmərəli format **Parquet zstd**dir: CSV-dən təxminən 8,5 dəfə (34.9/4.1), snappy-dən 1,6 dəfə kiçikdir; oxu sürəti snappy ilə eynidir. JSONL CSV-dən 2,1 dəfə böyükdür (74.8/34.9), çünki hər sətirdə sütun adları təkrarlanır. Parquet sütunlu saxlayır, təkrarlanan kateqoriyalar yaxşı sıxışır və yalnız `amount` oxunanda digər sütunlara toxunulmur (0.008 s, JSONL-də 2.884 s).

## (b) Vergüllü store dəyəri
`"Bakı, Nərimanov"` dəyəri CSV-də dırnaq içində saxlanılıb (RFC 4180). CSV oxuyucu dırnaq içindəki vergülü ayırıcı saymır, ona görə sütunlar sürüşmür.

## (c) Ədədə çevrilməyən sətirlər
2441 sətirdə `amount` onluq ayırıcısı vergüllə yazılıb (məsələn `12,5`), ona görə `float()` xəta verir. Bu sətirləri vergülü nöqtəyə çevirərək emal etdim. 2441 sətir 807 772-nin təxminən 0,3%-dir. Atsaydım, bu sətirlərin məbləği cəmlərdən düşərdi.

## Üç üsulun müqayisəsi
| Üsul | Vaxt (s) | Peak yaddaş (MB) |
|---|---|---|
| Generator | 6.11 | 0.2 |
| pandas chunksize=200000 | 2.41 | 16.3 |
| DuckDB | 0.22 | 0.0* |

*tracemalloc DuckDB-nin C++ yaddaşını görmür. Üç nəticə eynidir (`math.isclose`, rel_tol=1e-9); kiçik fərqlər toplama sırasının fərqli olmasından ola bilər.

## Məsləhətlərdən öyrəndiklərim
- `Select-String` (grep əvəzi) ilə faylı açmadan vergüllü store dəyərlərinin dırnaqda olduğunu gördüm.
- DuckDB `DESCRIBE` ilə sütun tiplərinin avtomatik təxmin olunduğunu gördüm (amount tipi: VARCHAR, çünki vergüllü sətirlər (12,5) onu ədədə çevirməyə imkan vermir; id BIGINT, sold_at DATE).

**(c) əlavə:** 2441 sətir 807 772-nin 0,30%-dir (2441 / 807 772). Bu sətirləri atsaydım, hər qrupun cəmi təxminən 0,3% az çıxardı və nəticə düzgün olmazdı.

*Qeyd: ekran 1-dəki 33,3 MB ikilik (1 MB = 1 048 576 bayt), hesabatdakı 34.9 MB onluq (1 MB = 1 000 000 bayt) ölçüdür; fayl eynidir.*
