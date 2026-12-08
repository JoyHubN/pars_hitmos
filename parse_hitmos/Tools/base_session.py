import requests, time
from urllib.parse import urljoin

from parse_hitmos.Classes.tracks import TracksList
from parse_hitmos.Config.load_data import SID
from parse_hitmos.Tools.headers import get_headers
from parse_hitmos.Tools.retry_func import safe_get_main_url

class BaseSessionHandlerRating:
    def __init__(self):
        self._session = None
        self._sid = SID()
        self._base_url = ''
        self._song_rated = ''
        self._main_url='https://hitmos.pro/'
        self.tracks_list = TracksList()
        self._create_session()
        

    def _create_session(self):
        __start = time.time()
        __headers = get_headers()
        _cookies = {'sid': self._sid.get_sid()}        
        
        self._session = requests.Session()
        __response = safe_get_main_url(self, self._main_url, headers=__headers, cookies=_cookies, timeout=5)
        
        if __response.status_code == 403:
            __response = self._session.get(self._main_url, cookies={'sid':self._sid.get_sid()}, headers=__headers, allow_redirects=True)
            self._sid.write_sid(self._session.cookies.get_dict())

        __end = time.time()
        
        self.tracks_list.time_load_main_url = f'{__end-__start:.4}c'

        self._base_url = __response.url
        self._song_rated = urljoin(__response.url, 'songs/top-rated')



class BaseSessionHandlerRatingPage:
    def __init__(self):
        self._session = None
        self._sid = SID()
        self._base_url = ''
        self._song_rated = ''
        self.__main_url='https://hitmos.pro/'
        self.tracks_list = TracksList()
        self._create_session()

    def _create_session(self):
        __start = time.time()
        __headers = get_headers()
        _cookies = {'sid': self._sid.get_sid()}        
    
        self._session = requests.Session()
        __response = safe_get_main_url(self, self.__main_url, headers=__headers, cookies=_cookies, timeout=5)

        if __response.status_code == 403:
            __response = self._session.get(self.__main_url, cookies={'sid':self._sid.get_sid()}, headers=__headers, allow_redirects=True)
            self._sid.write_sid(self._session.cookies.get_dict())


        __end = time.time()
        
        self.tracks_list.time_load_main_url = f'{__end-__start:.4}c'
        self._base_url = __response.url
        self._song_rated_more1 = urljoin(__response.url, 'songs/top-rated/start/')
        self._song_rated = urljoin(__response.url, 'songs/top-rated')


class BaseSessionHandlerInputTracks:
    def __init__(self):
        self._base_url = None
        self._search_url = None
        self._session = None
        self._sid = SID()
        self.tracks_list = TracksList()
        self.__main_url='https://hitmos.pro/'
        
        self._create_session()

    def _create_session(self):
        __start = time.time()
        __headers = get_headers()
        _cookies = {'sid': self._sid.get_sid()}        

        self._session = requests.Session()
        __response = safe_get_main_url(
            self, self.__main_url, headers=__headers, cookies=_cookies, timeout=(5, 15)
        )

        if __response.status_code == 403:
            __response = self._session.get(self.__main_url, cookies={'sid':self._sid.get_sid()}, headers=__headers, allow_redirects=True)
            self._sid.write_sid(self._session.cookies.get_dict())
        
        __end = time.time()
        
        self.tracks_list.time_load_main_url = f'{__end-__start:.4}c'
        self._base_url = __response.url
        self._search_url = urljoin(self._base_url, 'search?q=')
