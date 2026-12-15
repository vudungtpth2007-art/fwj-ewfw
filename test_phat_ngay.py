from phat_ngay import Playlist, play_now


def _build_playlist(codes):
    playlist = Playlist()
    for code in codes:
        playlist.add_last(code)
    return playlist


def test_play_now_middle():
    playlist = _build_playlist(["ZM001", "ZM002", "ZM003", "ZM004"])
    result = play_now(playlist, "ZM003")

    assert result is True
    assert playlist.to_text() == "ZM003 -> ZM001 -> ZM002 -> ZM004 -> None"
    assert playlist.size == 4
    assert playlist.tail.value == "ZM004"


def test_play_now_tail_updates_tail():
    playlist = _build_playlist(["ZM003", "ZM001", "ZM002", "ZM004"])
    result = play_now(playlist, "ZM004")

    assert result is True
    assert playlist.to_text() == "ZM004 -> ZM003 -> ZM001 -> ZM002 -> None"
    assert playlist.size == 4
    assert playlist.tail.value == "ZM002"

    playlist.add_last("ZM005")
    assert playlist.to_text() == "ZM004 -> ZM003 -> ZM001 -> ZM002 -> ZM005 -> None"
    assert playlist.size == 5
    assert playlist.tail.value == "ZM005"


def test_play_now_already_head():
    playlist = _build_playlist(["ZM004", "ZM003", "ZM001", "ZM002"])
    result = play_now(playlist, "ZM004")

    assert result is True
    assert playlist.to_text() == "ZM004 -> ZM003 -> ZM001 -> ZM002 -> None"
    assert playlist.size == 4
    assert playlist.tail.value == "ZM002"

    single = _build_playlist(["ZM001"])
    assert play_now(single, "ZM001") is True
    assert single.to_text() == "ZM001 -> None"
    assert single.size == 1
    assert single.head is single.tail


def test_play_now_not_found():
    playlist = _build_playlist(["ZM004", "ZM003", "ZM001", "ZM002"])
    result = play_now(playlist, "ZM999")

    assert result is False
    assert playlist.to_text() == "ZM004 -> ZM003 -> ZM001 -> ZM002 -> None"
    assert playlist.size == 4
    assert playlist.tail.value == "ZM002"


def test_play_now_empty_playlist():
    empty = Playlist()
    result = play_now(empty, "ZM001")

    assert result is False
    assert empty.head is None
    assert empty.tail is None
    assert empty.size == 0
