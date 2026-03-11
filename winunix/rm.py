import argparse, shutil
from pathlib import Path
from pathlike_typing import PathLike

__all__ = ['command', 'main']


def command(*files: PathLike, recurse: bool = False, force: bool = False):
    for file in files:
        file = Path(file)
        if recurse: file.unlink(missing_ok=force)
        else: shutil.rmtree(file, ignore_errors=force)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('files', nargs='*')
    parser.add_argument('--recurse', '-r', action='store_true')
    parser.add_argument('--force', '-f', action='store_true')

    args = parser.parse_args()
    command(*args.files, recurse=args.recurse, force=args.force)


if __name__ == '__main__': main()
