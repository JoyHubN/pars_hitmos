import time

from bs4 import BeautifulSoup
from urllib.parse import quote, urljoin

from parse_hitmos.Classes.tracks import Track, TracksList
from parse_hitmos.Tools.retry_func import safe_get
from parse_hitmos.Tools.headers import get_headers
from parse_hitmos.Tools.base_session import BaseSessionHandlerInputTracks
from parse_hitmos.Classes.excepts import NoFoundTrack, MaxTrack, MusicName, AmountErr
from parse_hitmos.Tools.replace_symbol import replace_symbol_in_title

class EnteredTrack(BaseSessionHandlerInputTracks):
    """Поиск треков по названию песни или исполнителю.

    При создании объекта выполняются запросы к сайту и сбор данных.
    Если найдено меньше треков, чем запрошено, возвращаются доступные.

    Args:
        music_name (str): Поисковый запрос: название песни, исполнитель
            или их сочетание.
        amount (int): Максимальное количество треков, от 1 до 48.

    Attributes:
        get (TracksList): Список найденных объектов Track с информацией
            о времени загрузки сайта и обработки данных.
        count_tracks (int): Фактическое количество полученных треков
            после завершения сбора данных.

    Raises:
        MusicName: Если поисковый запрос не является строкой.
        AmountErr: Если количество не является целым числом
            или меньше 1.
        MaxTrack: Если запрошено больше 48 треков.
        NoFoundTrack: Если сайт сообщил об отсутствии результатов.
    """



    def __init__(self, music_name:str, amount: int):
        if not isinstance(music_name, str): raise MusicName
        if (not isinstance(amount, int)) or (amount <= 0): raise AmountErr

        self.music_name = music_name
        self.__amount = int(amount)
        
        super().__init__()

        self.__get_info

    @property
    def __get_info(self):

        if self.__amount > 48:
            raise MaxTrack
        else:
            
            __start = time.time()
            __headers = get_headers()
            __search_url = self._search_url+quote(self.music_name)
            __response = safe_get(self, __search_url, headers=__headers)
            __soup = BeautifulSoup(__response.text, "html.parser")

            if __soup.find('h2', class_='tracks__title content-item-title'):
                raise NoFoundTrack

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
    
   
    @property
    def get(self) -> TracksList: return self.tracks_list
