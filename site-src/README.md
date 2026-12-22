# Сайт лаки лаки: HTML-макет

Готовая страница лежит в `../site/index.html`. Здесь то, из чего она собирается:
`prices.py` (прайс), `style.css`, `script.js`, `build.py` (тексты и сборка).

    python3 build.py                 # собрать ../site/index.html
    python3 build.py site-odin-fajl.html   # плюс версия одним файлом

`hero.py` продолжает однотонный фон портретов для первого экрана, `assets.py` готовит остальные картинки и ролик.
`check_prices.py` сверяет прайс с данными, снятыми с текущего сайта.
