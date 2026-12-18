# Qərarlar jurnalı (ID: 2026201188)

1. **Vergüllü məbləğləri çevirdim, atmadım.** 2441 sətirdə (təxminən 0,3%) amount `12,5` formatındadır. Atmağı rədd etdim, çünki məlumat itər və cəmlər dəyişərdi.
2. **Parquet zstd seçdim.** 4.1 MB (snappy 6.6 MB, CSV 34.9 MB); oxu 0.036 s, snappy ilə eynidir. Snappy-ni rədd etdim, çünki 1,6 dəfə böyükdür, yazma fərqi (0.257 vs 0.226 s) cüzidir.
3. **pandas-da chunksize=200000 seçdim.** 807 772 sətir təxminən 4 hissəyə bölünür, peak yaddaş 16.3 MB, vaxt 2.41 s. Bütün faylı birdən oxumağı rədd etdim, çünki yaddaş çox olardı.
