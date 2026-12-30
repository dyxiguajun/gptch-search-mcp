import json
from concurrent.futures import ThreadPoolExecutor

from personal_search.storage import Store


def test_replacement_preserves_other_tasks_and_export_order(tmp_path):
    store = Store(tmp_path)
    for task in ["first", "second"]:
        store.save_item(task, {"id": "a", "title": "oldtitle", "cookie": "omit"})
    store.save_item("first", {"id": "b", "title": "other"})
    store.save_item("first", {"id": "a", "title": "newtitle", "text": "小 测试"})
    assert [row["task_id"] for row in store.archive_search("oldtitle")] == ["second"]
    assert [row["task_id"] for row in store.archive_search("newtitle")] == ["first"]
    assert [item["id"] for item in store.items("first")] == ["b", "a"]
    exported = (tmp_path / "searches/first/items.jsonl").read_text(encoding="utf-8")
    assert "omit" not in exported
    assert [json.loads(line)["title"] for line in exported.splitlines()] == [
        "oldtitle", "other", "newtitle"
    ]


def test_concurrent_replacements_leave_one_matching_search_row(tmp_path):
    store = Store(tmp_path)
    with ThreadPoolExecutor(max_workers=4) as workers:
        list(workers.map(lambda i: store.save_item("same", {"id": "a", "title": f"entry {i}"}), range(8)))
    rows = store.archive_search("entry")
    assert len(rows) == 1
    assert rows[0]["title"] == store.items("same")[0]["title"]
