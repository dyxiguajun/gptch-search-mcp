from unittest.mock import Mock

from personal_search.results import fetch_saved


def test_window_crosses_tracks_and_counts_later_pages():
    store = Mock()
    pages = []
    for page in (1, 2, 3):
        tracks = [
            {"id": i, "language": "zh", "segments": [{"text": str(j)} for j in range(4)]}
            for i in (5, 6)
        ]
        pages.append({
            "page": page, "cid": page + 20,
            "subtitles": {"tracks": tracks, "status": "ok"},
            "danmaku": {"danmaku": [{"text": str(j)} for j in range(4)]},
        })
    store.items.return_value = [{"id": "bv", "url": "", "title": "", "pages": pages}]
    result = fetch_saved(store, "t", "bv", "subtitles", 3, 6)
    assert result["total_saved"] == 24 and result["next_offset"] == 9
    assert len(result["coverage"]) == 3 and result["has_more"]
    assert [(r["page"], r["track_id"], r["text"]) for r in result["records"]] == [
        (1, 5, "3"), (1, 6, "0"), (1, 6, "1"), (1, 6, "2"), (1, 6, "3"), (2, 5, "0"),
    ]
    result = fetch_saved(store, "t", "bv", "danmaku", 11, 3)
    assert result["total_saved"] == 12 and not result["has_more"]
    assert result["records"] == [{"page": 3, "text": "3"}]
    assert not fetch_saved(store, "t", "bv", "danmaku", 100, 1)["records"]
