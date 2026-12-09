# Гайд по инструментам: OSINT / GEOINT (на базе Kseen715/ctf)

Ниже разобран боевой стек из `Kseen715/ctf` с практическими сценариями, чтобы вся команда знала, **зачем** открывать каждую ссылку.

---

## Карта инструментов из Kseen715/ctf: что когда открывать

| Ситуация на фото / в условии | Инструмент | Что именно даёт |
| :--- | :--- | :--- |
| Нужно определить **место по старому фото** | [pastvu](https://pastvu.com/) | Архивные фото с точными координатами и ракурсом |
| В кадре **типовые дома в РФ/СНГ** | [domophoto](https://domophoto.ru/map.php) | Поиск зданий по серии, этажности и базе снимков |
| Нужна **высота зданий и 3D-форма крыш** | [f4map](https://demo.f4map.com) | 3D-карта OpenStreetMap для сверки силуэта застройки |
| В кадре **чёткие тени, но нет вывесок** | [SunCalc](https://www.suncalc.org/) | По углу тени и времени EXIF определяет широту/азимут |
| Видны **горы / линия горизонта** | [udeuschle/panoramas](https://www.udeuschle.de/panoramas/makepanoramas_en.htm) | Строит панораму вершин с любой точки мира |
| Видны **ЛЭП, солнечные панели, вышки, трубы** | [Open Infrastructure Map](https://openinframap.org/) | Карта энергосетей, подстанций и телеком-магистралей |
| В тексте/логах есть **MCC, MNC, LAC, CID** | [opencellid](https://opencellid.org/) | Точные координаты сотовой вышки по идентификаторам |
| В тексте/дампе есть **SSID или BSSID (MAC) Wi-Fi** | [WIGLE](https://wigle.net/) | Карта точек доступа Wi-Fi по всему миру |
| Упоминается **трек пробежки / велозаезда** | [STRAVA heatmap](https://www.strava.com/maps/global-heatmap) | Тепловая карта маршрутов (сравнивается форма троп/дорог) |
| Иероглифы на вывеске (нужно перевести) | [Draw Chinese](https://www.drawchinese.com/) / [i2OCR](https://www.i2ocr.com/free-online-chinese-simplified-ocr) | Распознавание китайских иероглифов с фото или рисунка |
| Точный поиск по **РФ / СНГ** | [Yandex Maps](https://yandex.ru/maps) | Панорамы улиц, точная нумерация домов и вывески |
| Поиск по **Европе / США / миру** | [Google Earth](https://earth.google.com/web/) / [Google Maps](https://www.google.com/maps/) | Спутник, история снимков по годам и Street View |

---

## Сценарий 1: Геолокация по фотографии (пошагово)

1. **Метаданные и поиск по картинке (первые 60 секунд):**
   - Прогони файл через `exiftool photo.jpg` — проверь `GPS Position`, `Create Date`, модель камеры.
   - Сделай обратный поиск по картинке через **Яндекс Картинки** (лучше всего ищет архитектуру и места в РФ/СНГ) и **Google Lens**.
2. **Визуальный разбор через ИИ:**
   - Загрузи фото в **Qwen** с промптом №1 из [prompts/06-osint-geoint.md](../prompts/06-osint-geoint.md). Пусть он выпишет мелкие детали: язык вывески, код региона на номере, форму дорожных знаков, тип трамвайных/троллейбусных проводов.
3. **Сужение района:**
   - Если это РФ/СНГ и есть жилой дом → проверь серию на [domophoto](https://domophoto.ru/map.php) и открой панорамы в [Yandex Maps](https://yandex.ru/maps).
   - Если есть ЛЭП/ТЭЦ/трубы → сверь линии на [Open Infrastructure Map](https://openinframap.org/).
   - Если известно время съёмки и видна длинная тень → открой [SunCalc](https://www.suncalc.org/) и проверь азимут солнца.
4. **Финальная проверка ракурса:**
   - Сверь взаимное расположение зданий в 3D через [f4map](https://demo.f4map.com) или [Google Earth](https://earth.google.com/web/).

---

## Сценарий 2: Поиск по никнейму, домену или геометкам соцсетей

1. **Зацепки по РФ/СНГ:** запусти **Алису** с промптом №2 из [prompts/06-osint-geoint.md](../prompts/06-osint-geoint.md) для точных дорков по Яндексу.
2. **Публичный код и история:** если дан никнейм или почта, проверь GitHub (`https://github.com/<nick>`), историю коммитов (там часто остаётся email автора) и архив страниц [Wayback Machine](https://web.archive.org/).
3. **Видео и фото с геометками:**
   - Для YouTube по координатам и дате используй [mattw.io/youtube-geofind](https://mattw.io/youtube-geofind/location).
   - Для твитов в заданном радиусе — [birdhunt](https://birdhunt.huntintel.io/).
   - Для фото на карте — [Flickr/map](https://www.flickr.com/map).
4. **Телеметрия (вышки и Wi-Fi):** если в условии/файле нашлись `BSSID`/`SSID` — сразу забивай в [WIGLE](https://wigle.net/); если `MCC/MNC/LAC/CID` — в [opencellid](https://opencellid.org/).
