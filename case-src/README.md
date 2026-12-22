# Кейс «Лаки Лаки»

Готовая страница: `../case/index.html`. Собирается командой `python3 build.py`.
Имена, ссылки и адрес для кнопки «Обсудить проект» задаются в начале `build.py`: `NAME`, `NAME_URL`, `ANG`, `ANG_URL`, `TALK`.
Макет шириной 1400 px: каждый блок страницы можно снять отдельной картинкой для Behance.

- `assets.py <картинки хаба> <снимки экранов> <рендеры>`: готовит картинки в `../case/img`
- `3d/`: предметные мокапы (вывеска, чашка, пакеты, уход, ноутбук, телефоны). Blender как модуль Python:

```
python3 -m venv 3d/venv && 3d/venv/bin/pip install bpy svgelements numpy pillow shapely
node 3d/art.mjs                                          # печать для предметов: логотип, цветок, визитки
SHOTS=<снимки экранов> K=1 Q=.7 3d/venv/bin/python 3d/scenes.py cover sign cup   # K: размер, Q: качество
```
