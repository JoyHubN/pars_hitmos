import time

from bs4 import BeautifulSoup

from urllib.parse import urljoin

from parse_hitmos.Classes.tracks import TracksList, Track
from parse_hitmos.Tools.headers import get_headers
from parse_hitmos.Classes.excepts import CountTracksErr
from parse_hitmos.Tools.base_session import BaseSessionHandlerRating
from parse_hitmos.Tools.retry_func import safe_get
from parse_hitmos.Tools.replace_symbol import replace_symbol_in_title


class RatingCount(BaseSessionHandlerRating):
    """Получение заданного количества рейтинговых треков.

    При создании объекта выполняются запросы к сайту и сбор данных.
    Если на странице меньше треков, чем запрошено, возвращаются доступные.

    Args:
        count_tracks (int): Максимальное количество треков, от 1 до 48.

    Attributes:
        get (TracksList): Список найденных объектов Track с информацией
            о времени загрузки сайта и обработки данных.
        count_tracks (int): Фактическое количество полученных треков
            после завершения сбора данных.

    Raises:
        CountTracksErr: Если количество треков не является целым числом
            или меньше 1.
        ValueError: Если запрошено больше 48 треков.
    """


    def __init__(self, count_tracks):
        if (not isinstance(count_tracks, int)) or (count_tracks <= 0): raise CountTracksErr

        self.count_tracks = count_tracks

        super().__init__()
        
        self.__count_selection
    
    @property
    def __count_selection(self) -> dict[str, list[dict[str, None | str]]]:
        
        if self.count_tracks > 48: 
            raise ValueError('Only <= 48')
        
        else:
            __start = time.time()
            __headers = get_headers()
            __request = safe_get(self, self._song_rated, headers=__headers)
            __soup = BeautifulSoup(__request.text, 'html.parser')

            __track_titles = [i.text.strip() for i in __soup.find_all("div", class_="track__title")]
            __track_artists = [i.text.strip() for i in __soup.find_all("div", class_="track__desc")]
            __track_duration = [i.text.strip() for i in __soup.find_all("div", class_="track__fulltime")]
            __track_pictures = [f"{i.get('style')[23:-3]}" for i in __soup.find_all("div", class_="track__img")]
            __track_urls_dow = [i.get('href') for i in __soup.find_all('a', class_='track__download-btn')]
            __track_url = [f"{self._base_url[:-1]}{tra_url.get('href')}" for tra_url in __soup.find_all('a', class_='track__info-l')]


            for idx in range(0, len(__track_titles)):
                self.tracks_list.append(
                    Track(
                        author=__track_artists[idx],
                        title=replace_symbol_in_title(__track_titles[idx]),
                        duration=__track_duration[idx],
                        picture_url=__track_pictures[idx],
                        track_url=__track_url[idx],
                        download_url=urljoin(self._base_url, __track_urls_dow[idx])
                    )
                )
                
            __end = time.time()
            self.tracks_list.time_parsing = f'{__end-__start:.4}c'
            self.count_tracks = len(self.tracks_list)

            self._session.close()
        
  
    @property
    def get(self) -> TracksList: return self.tracks_list
    
