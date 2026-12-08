# pars-hitmotop

Парсер музыкального сайта [hitmos.pro](https://hitmos.pro/): поиск треков, получение рейтинга по количеству треков или по нескольким страницам.

Изменения относительно установленной версии 1.0.5 перечислены в [CHANGELOG.md](CHANGELOG.md).

## Оглавление

- [Установка](#установка)
- [Что можно получить](#что-можно-получить)
- [Использование](#использование)
- [Данные трека](#данные-трека)
- [Скорость получения данных](#скорость-получения-данных)

## Установка

Пакет публикуется в PyPI под именем **pars-hitmotop**. Установите его через pip. Версия из PyPI может отличаться от локальной и иметь другой интерфейс.

Для работы с локальным кодом установите зависимости из [requirements.txt](requirements.txt) и запускайте программу из корня проекта в выбранном виртуальном окружении.

## Что можно получить

- Рейтинговые треки: от 1 до 48 — [RatingCount](parse_hitmos/rating_tracks_count.py:26).
- Рейтинг за первые несколько страниц: от 1 до 11 страниц — [RatingPage](parse_hitmos/rating_tracks_page.py:23).
- Поиск по названию или исполнителю: до 48 треков за один вызов — [EnteredTrack](parse_hitmos/entered_tracks.py:26).

Количество найденных треков зависит от ответа сайта. При выборе страниц собираются все найденные на них треки; строго 48 элементов на каждой странице не гарантируется.

## Использование

### Поиск

Создайте [EnteredTrack](parse_hitmos/entered_tracks.py:26), передав строку с названием песни или исполнителем и нужное количество треков. Например: запрос «linkin park», количество 10.

```python
from parse_hitmos import EnteredTrack

result = EnteredTrack('linkin park', 10)

for track in result.get:
    print(f'{track.author} — {track.title} ({track.duration})')
```

### Рейтинг по количеству

Создайте [RatingCount](parse_hitmos/rating_tracks_count.py:26), передав нужное количество треков. Например: 10.

```python
from parse_hitmos import RatingCount

result = RatingCount(10)

for track in result.get:
    print(f'{track.author} — {track.title} ({track.duration})')
```

### Рейтинг по страницам

Создайте [RatingPage](parse_hitmos/rating_tracks_page.py:23), передав количество страниц. Например: 11 означает сбор первых одиннадцати страниц, а не только одиннадцатой.

```python
from parse_hitmos import RatingPage

# Получить треки с первых двух страниц рейтинга.
result = RatingPage(2)

for track in result.get:
    print(f'{track.author} — {track.title} ({track.duration})')
```

### Получение результата

После создания объекта прочитайте свойство **[get](parse_hitmos/entered_tracks.py:78)**. Оно возвращает [TracksList](parse_hitmos/Classes/tracks.py:15) — список объектов треков. Его можно перебирать обычным циклом и читать поля каждого элемента.

```python
from parse_hitmos import EnteredTrack

result = EnteredTrack('linkin park', 5)
tracks = result.get

print(f'Получено треков: {len(tracks)}')
print(f'Открытие сайта: {tracks.time_load_main_url}')
print(f'Запрос и обработка: {tracks.time_parsing}')

for track in tracks:
    print(f'Исполнитель: {track.author}')
    print(f'Название: {track.title}')
    print(f'Длительность: {track.duration}')
    print(f'Обложка: {track.picture_url}')
    print(f'Страница трека: {track.track_url}')
    print(f'Ссылка скачивания: {track.download_url}')
    print('---')
```

Каждый пример можно запускать отдельно из корня проекта в окружении с установленными зависимостями. При запуске выполняются реальные запросы к сайту, поэтому нужен интернет.

Рабочий пример поиска с выводом всех полей: [test3.py](test3.py:4).

## Данные трека

Каждый элемент результата — объект [Track](parse_hitmos/Classes/tracks.py:6).

| Поле | Что содержит |
|---|---|
| [author](parse_hitmos/Classes/tracks.py:7) | Исполнитель |
| [title](parse_hitmos/Classes/tracks.py:8) | Название |
| [duration](parse_hitmos/Classes/tracks.py:9) | Длительность |
| [picture_url](parse_hitmos/Classes/tracks.py:10) | Ссылка на обложку |
| [track_url](parse_hitmos/Classes/tracks.py:11) | Страница трека |
| [download_url](parse_hitmos/Classes/tracks.py:12) | Ссылка скачивания, полученная со страницы |

У списка также доступны [time_load_main_url](parse_hitmos/Classes/tracks.py:23) — время открытия сайта и [time_parsing](parse_hitmos/Classes/tracks.py:24) — время запроса и обработки данных. Значения записаны строками с обозначением секунд.

В локальной версии удалены старые отдельные свойства для получения авторов, названий и ссылок, а также дополнительный флаг разрешения прямых ссылок. Ссылка скачивания из результата не означает, что программа отдельно проверила загрузку аудиофайла.

## Скорость получения данных

| Операция | Повторов | Минимум | Среднее | Максимум |
|---|---:|---:|---:|---:|
| [RatingPage](parse_hitmos/rating_tracks_page.py:23): первые 11 страниц | 5 | 3,299 с | 3,589 с | 3,759 с |
| [RatingCount](parse_hitmos/rating_tracks_count.py:26): 48 треков | 5 | 0,537 с | 0,627 с | 0,716 с |
| [EnteredTrack](parse_hitmos/entered_tracks.py:26): «linkin park», до 48 треков | 5 | 0,706 с | 0,863 с | 1,329 с |

Старые таблицы для получения прямых ссылок удалены: соответствующего режима в локальной версии больше нет. Для других количеств треков и страниц время здесь не приводится, поскольку текущий тест их не измеряет.
