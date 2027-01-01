"""用本機 ffmpeg 與 whisper.cpp 產生可核對的原始辨識稿。"""
import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", type=Path)
    ap.add_argument("--model", type=Path, required=True, help="whisper.cpp 相容的本機 GGML 模型")
    ap.add_argument("--out", type=Path, required=True, help="尚未存在的新資料夾")
    ap.add_argument("--language", default="zh", choices=["zh", "en", "auto"])
    ap.add_argument("--cpu", action="store_true")
    ap.add_argument("--start", type=int, default=0, help="開始秒數，字幕時間相對於該片段")
    ap.add_argument("--seconds", type=int, help="先試轉幾秒")
    a = ap.parse_args()
    media, model = a.input.resolve(), a.model.resolve()
    if not media.is_file() or not model.is_file():
        ap.error("請提供本機媒體檔和相容的模型檔")
    if a.out.exists() or a.out.is_symlink():
        ap.error("輸出位置已存在，請另選新資料夾")
    if a.start < 0 or (a.seconds is not None and a.seconds <= 0):
        ap.error("請檢查開始秒數與長度")
    ff, cli = shutil.which("ffmpeg"), shutil.which("whisper-cli")
    if not ff or not cli:
        ap.error("請先備妥 ffmpeg 與 whisper.cpp 的 whisper-cli")
    with tempfile.TemporaryDirectory(prefix="local-asr-") as scratch:
        work = Path(scratch)
        wav = work / "voice.wav"
        cmd = [ff, "-nostdin", "-v", "error", "-protocol_whitelist", "file,pipe",
               "-ss", str(a.start), "-i", str(media)]
        if a.seconds:
            cmd += ["-t", str(a.seconds)]
        subprocess.run(cmd + ["-vn", "-map", "0:a:0", "-ac", "1", "-ar", "16000",
                              "-c:a", "pcm_s16le", str(wav)], check=True)
        cmd = [cli, "-m", str(model), "-f", str(wav), "-l", a.language,
               "-otxt", "-osrt", "-of", str(work / "raw")]
        if a.cpu:
            cmd.append("-ng")
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
        files = [work / "raw.txt", work / "raw.srt"]
        for src in files:
            if not src.is_file() or not src.read_text(encoding="utf-8-sig").strip():
                raise SystemExit("沒有可確認的文字，請核對音軌、片段或語言設定")
        if "-->" not in files[1].read_text(encoding="utf-8-sig"):
            raise SystemExit("缺少字幕時間，請核對工具輸出")
        a.out.mkdir(parents=True, exist_ok=False)
        for src in files:
            shutil.copyfile(src, a.out / src.name)
        print(f"已產生 raw.txt 與 raw.srt。時間原點為原檔第 {a.start} 秒，請抽聽核對。")


if __name__ == "__main__":
    main()
