from collections.abc import Iterable
from dataclasses import dataclass


@dataclass(slots=True, kw_only=True)
class Track:
    author: str
    title: str
    duration: str
    picture_url: str | None = None
    track_url: str | None = None
    download_url: str | None = None


class TracksList(list[Track]):
    def __init__(
        self,
        tracks: Iterable[Track] = (),
        time_load_main_url: str = '0.0c',
        time_parsing: str = '0.0c',
    ) -> None:
        super().__init__(tracks)
        self.time_load_main_url = time_load_main_url
        self.time_parsing = time_parsing