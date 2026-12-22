import os

from datetime import datetime, timezone
from random import randint

def make_folder_from_file(file_path) -> str:
    modified_time: float | int = os.path.getmtime(file_path)
    modified_time: str = create_rfc3339(modified_time).replace('+00:00', "Z").replace(":", "-")
    path = f"../images/{modified_time}-{randint(1000,9999)}/"
    if not make_folder(path):
        return ""
    return path

def make_folder(file_path: str) -> str:
    print(f"making folder: {file_path}")
    for _ in range(5):
        os.makedirs(file_path)
        return file_path
    print("I don't know what to say here. This shouldn't happen. PANIK!")
    return ""

def open_folder(folder_path: str):
    if os.name != "nt": # check if not windows
        return
    from pathlib import Path
    folder_path = Path(folder_path).resolve()
    print(f"opening folder: {folder_path}")
    os.startfile(folder_path)

def main():
    time: str = create_rfc3339().replace('+00:00', "Z").replace(":", "-")
    folder_name: str = f"../images/{time}-{randint(1000,9999)}/"
    folder_name = make_folder(folder_name)
    open_folder(folder_name)
    print(f"Made folder: {folder_name}")

def create_rfc3339(timestamp: datetime|int|float = datetime.now(timezone.utc)) -> str:
    if not isinstance(timestamp, datetime):
        timestamp = datetime.fromtimestamp(timestamp, timezone.utc)
    if not is_tz_aware(timestamp):
        raise Exception("Timestamp must be aware")
    timestamp = timestamp.astimezone(timezone.utc)
    return timestamp.isoformat(timespec='seconds')

def is_tz_aware(dt: datetime) -> bool:
    return dt.tzinfo is not None and dt.tzinfo.utcoffset(dt) is not None

if __name__ == "__main__":
    main()