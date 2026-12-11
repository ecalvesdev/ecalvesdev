---
name: extract_alpha_frames
description: Extract a sequence of transparent WebP frames from a MOV/MP4 video or GIF.
---

# Extract Alpha Frames Skill

This skill allows you to transform a video (especially **ProRes 4444** or **HEVC with Alpha** .mov) or a GIF into a sequence of WebP images while preserving full transparency (alpha channel). This is ideal for scroll-driven animations in high-end landing pages.

## Usage

Run the extraction script with the source file and desired options.

### Basic Extraction (120 frames)
```bash
python3 .agents/skills/extract_alpha_frames/scripts/extract_alpha.py "path/to/video.mov" --output "ASSETS/frames"
```

### GIF Extraction
```bash
python3 .agents/skills/extract_alpha_frames/scripts/extract_alpha.py "path/to/animation.gif" --output "ASSETS/frames_gif"
```

### Extraction with Resizing
```bash
python3 .agents/skills/extract_alpha_frames/scripts/extract_alpha.py "path/to/video.mov" --output "ASSETS/frames" --width 1080 --count 150
```

## Options
- `source`: (Required) Path to the MOV, MP4, or GIF file.
- `--output`, `-o`: Output directory (default: `frames_out`).
- `--count`, `-c`: Number of frames to extract (default: 120, for videos).
- `--width`, `-w`: Target width for resizing (optional).

## Setup & Installation

Before using the skill, you need to install the following dependencies:

```bash
pip install -r .agents/skills/extract_alpha_frames/requirements.txt
```

Alternatively, you can install them manually:
```bash
pip install Pillow imageio-ffmpeg
```

## Requirements
- `Pillow` (PIL): For frame manipulation and WebP encoding.
- `imageio-ffmpeg`: Provides a bundled ffmpeg binary to handle advanced video codecs (like ProRes 4444) and the alpha channel.
