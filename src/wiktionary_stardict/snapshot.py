from collections.abc import Iterator
from pathlib import Path

from libzim.writer import Item


def get_snapshot_date(identifier: str, test_pages: list[str]) -> str:
    from datetime import UTC, datetime

    import requests

    if len(test_pages) > 0:
        return datetime.now(UTC).isoformat().split("T")[0]
    r = requests.get(
        f"https://github.com/xxyzz/snapshot/releases/latest/download/{identifier}.json"
    )
    return r.json()["date"]


def get_user_agent() -> str:
    from importlib.metadata import version

    return f"wiktionary_stardict/{version('wiktionary_stardict')} (https://github.com/xxyzz/wiktionary_stardict)"


def init_requests_session():
    from requests import Session
    from requests.adapters import HTTPAdapter
    from urllib3.util import Retry

    s = Session()
    s.mount(
        "https://",
        HTTPAdapter(
            max_retries=Retry(total=5, backoff_factor=0.1, status_forcelist=[429])
        ),
    )
    s.headers.update({"user-agent": get_user_agent()})
    return s


def get_snapshot_release_name():
    import json
    from subprocess import run

    p = run(
        ["gh", "release", "view", "--repo", "xxyzz/snapshot", "--json", "name"],
        check=True,
        text=True,
        capture_output=True,
    )
    return json.loads(p.stdout)["name"]


def download_snapshot_zim(edition: str, test_pages: list[str]):
    from huggingface_hub import download_bucket_files

    if len(test_pages) == 0:
        release_name = get_snapshot_release_name()
        download_bucket_files(
            "xxyzz/wiktionary_stardict",
            files=[(f"snapshot/{release_name}/{edition}.zim", f"build/{edition}.zim")],
        )
    else:
        create_test_zim(edition, test_pages)


class MyItem(Item):
    def __init__(self, title, content):
        super().__init__()
        self.title = title
        self.content = content

    def get_path(self):
        return self.title

    def get_title(self):
        return self.title

    def get_mimetype(self):
        return "text/html"

    def get_contentprovider(self):
        from libzim.writer import StringProvider

        return StringProvider(self.content)

    def get_hints(self):
        from libzim.writer import Hint

        return {Hint.FRONT_ARTICLE: True}


def create_test_zim(edition: str, test_pages: list[str]):
    from datetime import UTC, datetime
    from urllib.parse import quote

    from libzim.reader import Archive
    from libzim.writer import Compression, Creator

    from .main import logger

    zim_path = Path(f"build/{edition}.zim")
    old_zim = None
    if zim_path.exists():
        old_zim = Archive(zim_path)
    new_zim_path = Path(f"build/{edition}_new.zim")
    with (
        Creator(new_zim_path)
        .config_compression(Compression.zstd)
        .config_indexing(False, "eng") as creator,
        init_requests_session() as session,
    ):
        zim_name = f"wiktionary_{edition}"
        for name, value in {
            "Name": zim_name,
            "Title": zim_name,
            "Creator": "xxyzz",
            "Publisher": "xxyzz",
            "Date": datetime.now(UTC).strftime("%Y-%m-%d"),
            "Description": zim_name,
            "Language": "eng",
        }.items():
            creator.add_metadata(name, value)
        creator.add_illustration(b"\x89PNG\x0d\x0a\x1a\x0a", 48)
        for test_page in test_pages:
            if old_zim is not None and old_zim.has_entry_by_title(test_page):
                entry = old_zim.get_entry_by_title(test_page)
                item = entry.get_item()
                creator.add_item(MyItem(test_page, bytes(item.content).decode("UTF-8")))
            else:
                quoted_title = quote(test_page, safe="")
                r = session.get(
                    f"https://{edition}.wiktionary.org/w/rest.php/v1/page/{quoted_title}/html",
                )
                if r.ok:
                    creator.add_item(MyItem(test_page, r.text))
                else:
                    logger.warning(
                        f'Download page "{test_page}" failed: {r.status_code=}'
                        f" {r.reason=} {r.text=}"
                    )
    new_zim_path.move(zim_path)


def open_zim(path: Path):
    from libzim.reader import Archive

    return Archive(path)


def get_zim_path(edition: str) -> Path:
    return Path(f"build/{edition}.zim")


def get_zim_page(zim, title: str) -> str:
    if not zim.has_entry_by_title(title):
        return ""
    entry = zim.get_entry_by_title(title)
    item = entry.get_item()
    return bytes(item.content).decode("UTF-8")


def iter_zim_pages(edition: str) -> Iterator[tuple[str, str]]:
    from .edition import EDITIONS

    zim_path = get_zim_path(edition)
    zim = open_zim(zim_path)
    for entry in zim:
        if not entry.title.startswith(
            EDITIONS[edition].get("ignore_prefixes", ())
        ) and not entry.title.endswith(EDITIONS[edition].get("ignore_suffixes", ())):
            item = entry.get_item()
            yield entry.title, bytes(item.content).decode("UTF-8")


def upload_hf_bucket(edition: str, date: str):
    from huggingface_hub import batch_bucket_files

    files = []
    for zst_file in Path("build").glob(f"*-{edition}.tar.zst"):
        files.append((zst_file, f"stardict/{date}/{edition}/{zst_file.name}"))
    batch_bucket_files("xxyzz/wiktionary_stardict", add=files)


def delete_hf_bucket_old_files():
    from huggingface_hub import batch_bucket_files, list_bucket_tree

    folders = [
        folder.path
        for folder in list_bucket_tree(
            "xxyzz/wiktionary_stardict", prefix="stardict", recursive=False
        )
    ]
    if len(folders) > 3:
        folders.sort()
        batch_bucket_files("xxyzz/wiktionary_stardict", delete=folders[:-3])


def update_hf_bucket_latest_folder(date: str):
    from huggingface_hub import copy_files

    delete_hf_bucket_old_files()
    copy_files(
        f"hf://buckets/xxyzz/wiktionary_stardict/stardict/{date}/",
        "hf://buckets/xxyzz/wiktionary_stardict/stardict/latest/",
    )
