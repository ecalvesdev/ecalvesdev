#!/usr/bin/env python3
import os
import sys
import argparse
import subprocess
from PIL import Image, ImageSequence
try:
    import imageio_ffmpeg
except ImportError:
    imageio_ffmpeg = None

def get_video_info(video_path):
    if not imageio_ffmpeg:
        return None, None, None
    
    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    cmd = [ffmpeg_exe, "-i", video_path]
    result = subprocess.run(cmd, capture_output=True, text=True)
    stderr = result.stderr
    
    # Simple parsing for dimensions and frame count (approximate)
    import re
    dim_match = re.search(r"Video:.*?, (\d+)x(\d+)", stderr)
    width = int(dim_match.group(1)) if dim_match else 0
    height = int(dim_match.group(2)) if dim_match else 0
    
    # Duration match
    dur_match = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", stderr)
    fps_match = re.search(r"(\d+(\.\d+)?) fps", stderr)
    
    total_frames = 0
    if dur_match and fps_match:
        h, m, s = map(float, dur_match.groups())
        duration = h * 3600 + m * 60 + s
        fps = float(fps_match.group(1))
        total_frames = int(duration * fps)
    
    return width, height, total_frames

def extract_from_video(video_path, output_dir, num_frames=120, target_width=None):
    if not imageio_ffmpeg:
        print("Error: imageio-ffmpeg is not installed.")
        return

    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    width, height, total_in_video = get_video_info(video_path)
    
    if not width or not height:
        print(f"Error: Could not determine video dimensions for {video_path}")
        return

    # Calculate scale
    out_w = target_width if target_width else width
    out_h = int(height * (out_w / width))
    out_h = out_h + (out_h % 2) # ensure even
    
    cmd = [
        ffmpeg_exe,
        "-i", video_path,
        "-vf", f"scale={out_w}:{out_h}",
        "-pix_fmt", "rgba",
        "-f", "rawvideo",
        "pipe:1"
    ]
    
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    frame_size = out_w * out_h * 4
    
    step = max(1, total_in_video // num_frames) if total_in_video > 0 else 1
    
    saved_count = 0
    frame_idx = 0
    
    print(f"Extracting {num_frames} frames from video (RGBA) to {output_dir}...")
    while saved_count < num_frames:
        raw = proc.stdout.read(frame_size)
        if len(raw) < frame_size:
            break
        
        if frame_idx % step == 0:
            img = Image.frombytes("RGBA", (out_w, out_h), raw)
            filename = os.path.join(output_dir, f"frame_{saved_count + 1:04d}.webp")
            img.save(filename, "WEBP", quality=80, alpha=True)
            saved_count += 1
            if saved_count % 20 == 0:
                print(f"  Saved {saved_count} frames...")
        
        frame_idx += 1
    
    proc.terminate()
    print(f"Extraction complete. {saved_count} frames saved.")

def extract_from_gif(gif_path, output_dir, target_width=None):
    print(f"Extracting frames from GIF (RGBA) to {output_dir}...")
    with Image.open(gif_path) as img:
        total_frames = getattr(img, "n_frames", 1)
        width, height = img.size
        
        out_w = target_width if target_width else width
        out_h = int(height * (out_w / width))

        i = 0
        for frame in ImageSequence.Iterator(img):
            rgba_frame = frame.convert("RGBA")
            if target_width:
                rgba_frame = rgba_frame.resize((out_w, out_h), Image.Resampling.LANCZOS)
            
            filename = os.path.join(output_dir, f"frame_{i + 1:04d}.webp")
            rgba_frame.save(filename, "WEBP", quality=80, alpha=True)
            i += 1
            if i % 20 == 0:
                print(f"  Saved {i} frames...")
    
    print(f"Extraction complete. {i} frames saved.")

def main():
    parser = argparse.ArgumentParser(description="Extract transparent frames (RGBA) from Video or GIF to WebP.")
    parser.add_argument("source", help="Path to Video (.mov, .mp4) or GIF file.")
    parser.add_argument("--output", "-o", default="frames_out", help="Output directory.")
    parser.add_argument("--count", "-c", type=int, default=120, help="Target number of frames (for video).")
    parser.add_argument("--width", "-w", type=int, help="Target width for resizing.")
    
    args = parser.parse_args()
    
    os.makedirs(args.output, exist_ok=True)
    
    if args.source.lower().endswith(('.gif')):
        extract_from_gif(args.source, args.output, args.width)
    else:
        extract_from_video(args.source, args.output, args.count, args.width)

if __name__ == "__main__":
    main()
