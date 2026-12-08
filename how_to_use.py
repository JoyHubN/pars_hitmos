from parse_hitmos.entered_tracks import EnteredTrack
from parse_hitmos.rating_tracks_count import RatingCount
from parse_hitmos.rating_tracks_page import RatingPage

from parse_hitmos.Classes.tracks import TracksList


def print_tracks(title: str, tracks: TracksList) -> None:
    print(f'\n=== {title} ===')
    print(f'Получено треков: {len(tracks)}')
    print(f'Открытие сайта: {tracks.time_load_main_url}')
    print(f'Запрос и обработка треков: {tracks.time_parsing}')

    for number, track in enumerate(tracks, start=1):
        print(f'\n{number}. {track.author} — {track.title}')
        print(f'Длительность: {track.duration}')
        print(f'Обложка: {track.picture_url}')
        print(f'Страница трека: {track.track_url}')
        print(f'Ссылка скачивания: {track.download_url}')


def main() -> None:
    # 1. Поиск: название песни или исполнитель, затем количество (от 1 до 48).
    search = EnteredTrack('linkin park', 5)
    print_tracks('Поиск linkin park', search.get)

    # 2. Рейтинг: нужное количество треков (от 1 до 48).
    rating = RatingCount(5)
    print_tracks('Первые 5 рейтинговых треков', rating.get)

    # 3. Рейтинг по страницам: количество первых страниц (от 1 до 11).
    # Одна страница возвращает все найденные на ней треки.
    pages = RatingPage(1)
    print_tracks('Первая страница рейтинга', pages.get)


if __name__ == '__main__':
    main()
