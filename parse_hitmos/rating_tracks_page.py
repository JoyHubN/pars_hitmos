import time

from bs4 import BeautifulSoup
from urllib.parse import urljoin

from parse_hitmos.Classes.tracks import Track, TracksList
from parse_hitmos.Tools.headers import get_headers
from parse_hitmos.Classes.excepts import PageError, PageCount
from parse_hitmos.Tools.base_session import BaseSessionHandlerRatingPage
from parse_hitmos.Tools.retry_func import safe_get
from parse_hitmos.Tools.replace_symbol import replace_symbol_in_title


class RatingPage(BaseSessionHandlerRatingPage):
    """Получение рейтинговых треков с первых страниц сайта.

    При создании объекта выполняются запросы к сайту и сбор данных.
    Треки со всех запрошенных страниц объединяются в один список.

    Args:
        page_count (int): Количество первых страниц для обработки,
            от 1 до 11. Например, 2 означает сбор первой и второй страниц.

    Attributes:
        get (TracksList): Список найденных объектов Track с информацией
            о времени загрузки сайта и обработки данных.
        count_tracks (int): Фактическое количество полученных треков
            после завершения сбора данных.

    Raises:
        PageCount: Если количество страниц не является целым числом
            или меньше 1.
        PageError: Если запрошено больше 11 страниц.
    """


    def __init__(self, page_count:int):
        if (not isinstance(page_count, int)) or (page_count <= 0): raise PageCount
        
        self.page_count = int(page_count)

        super().__init__()

        self.__page_selection


    @property
    def __page_selection(self):
 
        if self.page_count > 11: 
            raise PageError
        else:
            
            if self.page_count == 1:
                __start = time.time()
                __headers = get_headers()
                __response = safe_get(self, self._song_rated, headers=__headers, timeout=10)
                __soup = BeautifulSoup(__response.text, 'html.parser')

                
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
                
            else: 
                __start = time.time()
                self.page_count *= 48

                for page in range(0, self.page_count, 48):
                    __headers = get_headers()
                    __response = safe_get(
                        self, 
                        urljoin(
                            self._song_rated_more1, str(page)
                        ), 
                        cookies={
                            'sid': self._sid.get_sid()
                            }, 
                        headers=__headers, 
                        timeout=5
                    )
                    __soup = BeautifulSoup(__response.text, 'html.parser')

                    __track_titles = [i.text.strip() for i in __soup.find_all("div", class_="track__title")]
                    __track_artists = [i.text.strip() for i in __soup.find_all("div", class_="track__desc")]
                    __track_duration = [i.text.strip() for i in __soup.find_all("div", class_="track__fulltime")]
                    __track_pictures = [f"{i.get('style')[23:-3]}" for i in __soup.find_all("div", class_="track__img")]
                    __track_urls_dow = [f"{track_dow_url.get('href')}" for track_dow_url in __soup.find_all('a', class_='track__download-btn')]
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