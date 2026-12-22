# !/usr/bin/env python3

import subprocess
from pathlib import Path
from datetime import datetime

# 경로설정
SOURCE = Path("/mnt/hdd_alone_1tb/shared_storage")
BACKUP_DISK = Path("/mnt/backup_512")
BACKUP_ROOT = BACKUP_DISK / "shared_storage"

# Backup!
def backup():
    date = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    destination = BACKUP_ROOT / date

    # 원본 디렉터리 확인
    if not SOURCE.is_dir():
        raise RuntimeError("Source directory not found")

    # 백업 HDD 마운트 확인
    if not BACKUP_DISK.is_mount():
        raise RuntimeError("Backup disk is not mounted")

    # 백업 디렉터리 생성
    destination.mkdir(parents=True, exist_ok=False)

    print(f"[START] {date}", flush=True)

    # rsync 실행
    subprocess.run(
        [
            "rsync",
            "-a",
            "--human-readable",
            "--stats",
            f"{SOURCE}/",
            f"{destination}/",
        ],
        check=True,
    )

    print(f"[SUCCESS] {destination}", flush=True)


if __name__ == "__main__":
    backup()
