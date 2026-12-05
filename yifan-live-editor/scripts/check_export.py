"""Check a delivered media file with FFmpeg and extract frames for visual review."""
import argparse
import json
import subprocess
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('video', type=Path)
    parser.add_argument('out', type=Path)
    parser.add_argument('--intro', type=float, default=1.6)
    args = parser.parse_args()
    video = str(args.video.resolve())
    info = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', video]))
    duration = float(info['format']['duration'])
    if not 0 < args.intro < duration:
        parser.error('片头长度须小于总片长')
    types = {stream['codec_type'] for stream in info['streams']}
    if not {'video', 'audio'} <= types:
        parser.error('交付文件缺失画面或声音轨')
    subprocess.run(['ffmpeg', '-v', 'error', '-xerror', '-i', video, '-map', '0:v:0', '-map', '0:a:0', '-f', 'null', '-'], check=True)
    args.out.mkdir(parents=True, exist_ok=True)
    times = [0, max(0,args.intro-.15), min(duration*.98,args.intro+.12), (args.intro+duration)/2, max(0,duration-.25)]
    for i, at in enumerate(times):
        target = args.out / f'{i+1}-{at:.3f}.jpg'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(at), '-i', video, '-frames:v', '1', '-q:v', '2', str(target)], check=True)
        if not target.is_file() or not target.stat().st_size:
            raise RuntimeError(f'未能抽取 {at:.3f} 秒的画面')
    print(f'已完整解码画面与声音，总长 {duration:.3f} 秒。请对照定稿封面检查抽帧，并按原速试听。')


if __name__ == '__main__':
    main()
