import sys
import os
import hashlib
from datetime import datetime

def get_hashes(filepath):
    hash_md5 = hashlib.md5()
    hash_sha1 = hashlib.sha1()
    hash_sha256 = hashlib.sha256()
    with open(filepath, 'rb') as f:
        for chunk in iter(lambda: f.read(4096), b''):
            hash_md5.update(chunk)
            hash_sha1.update(chunk)
            hash_sha256.update(chunk)
    return hash_md5.hexdigest(), hash_sha1.hexdigest(), hash_sha256.hexdigest()

def format_time(time):
    if time is None:
        return 'N/A'
    return datetime.fromtimestamp(time).strftime('%Y-%m-%d %H:%M:%S')

def main():
    if len(sys.argv) < 2:
        print('Usage: python meta_call.py path/to/file')
        sys.exit(1)

    filepath = sys.argv[1]
    if not os.path.isfile(filepath):
        print('File not found:', filepath)
        sys.exit(1)

    start = os.stat(filepath)
    print('Name file:', os.path.basename(filepath))
    print('Full path:', os.path.abspath(filepath))
    print('-' * 40)
    print(f'Size: {os.path.getsize(filepath)} bytes')
    print('Creation time:', format_time(start.st_mtime))
    print('Modification time:', format_time(start.st_mtime))
    print('Access time:', format_time(start.st_atime))
    print(f'Rights: {oct(start.st_mode & 0o777)}')
    print('UID:', start.st_uid)
    print('GID:', start.st_gid)
    print('-' * 40)
    hash_md5, hash_sha1, hash_sha256 = get_hashes(filepath)
    print('MD5 hash:', hash_md5)
    print('SHA-1 hash:', hash_sha1)
    print('SHA-256 hash:', hash_sha256)
    print('-' * 40)

if __name__ == '__main__':
    main()