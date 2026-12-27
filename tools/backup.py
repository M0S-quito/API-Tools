#!/usr/bin/env python3

import subprocess
import shutil
from pathlib import Path
from datetime import datetime, timedelta

# 경로 설정
SOURCE_DISK = Path("/mnt/hdd_alone_1tb")
SOURCE = SOURCE_DISK / "shared_storage"

BACKUP_DISK = Path("/mnt/backup_512")
BACKUP_ROOT = BACKUP_DISK / "shared_storage"

# 백업 보존 기간
RETENTION_DAYS = 7
DATE_FORMAT = "%Y-%m-%d_%H-%M-%S"


# 백업 실행
def backup():
    date = datetime.now().strftime(DATE_FORMAT)
    destination = BACKUP_ROOT / date

    # 원본 HDD 마운트 확인
    if not SOURCE_DISK.is_mount():
        raise RuntimeError("Source disk is not mounted")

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


# 오래된 백업 삭제
def cleanup():
    if not BACKUP_DISK.is_mount():
        raise RuntimeError("Backup disk is not mounted")

    cutoff = datetime.now() - timedelta(days=RETENTION_DAYS)

    for folder in BACKUP_ROOT.iterdir():
        if not folder.is_dir() or folder.is_symlink():
            continue

        # 백업 날짜 형식 확인
        try:
            backup_date = datetime.strptime(
                folder.name, DATE_FORMAT
            )
        except ValueError:
            continue

        # 보존 기간이 지난 백업 삭제
        if backup_date < cutoff:
            shutil.rmtree(folder)
            print(f"[DELETE] {folder}", flush=True)


if __name__ == "__main__":
    backup()
    cleanup()
