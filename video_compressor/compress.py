import sys
import subprocess
from pathlib import Path

# 使い方:
#   python compress.py sample.MP4
# 例:
#   python compress.py sample.MP4

if len(sys.argv) < 2:
    print("使い方: python compress.py <input_video_file>")
    sys.exit(1)

input_file = sys.argv[1]
input_path = Path(input_file)

# 出力ファイル名: sample_compressed.MP4 のようにする
output_file = f"{input_path.stem}_compressed{input_path.suffix}"

# ffmpeg 実行
result = subprocess.run([
    "ffmpeg",
    "-i", input_file,
    "-vcodec", "libx264",
    "-crf", "28",
    output_file
])

if result.returncode != 0:
    print("圧縮に失敗しました（ffmpegがエラーを返しました）")
    sys.exit(result.returncode)

print(f"圧縮完了: {output_file}")
