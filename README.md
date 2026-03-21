<<<<<<< HEAD
# blue-magic
BlueMagic is a real-time computer vision app that simulates an invisibility cloak using color segmentation. After a 10-second calibration phase, it captures a stable background. Dark blue objects then become fully transparent—even during motion—revealing the scene behind while maintaining a natural camera experience..
=======
# Invisible Dark Blue Cloth 🔵🕶️
## 👤 Author
Sankalp Kumar

A real-time webcam application that makes **dark blue** objects completely invisible, revealing the background behind them — just like Harry Potter's invisibility cloak.

---

## How It Works

1. **Background Capture** — On startup the app captures ~60 frames (~2 seconds) of the scene without any dark blue objects. These frames are averaged together into a clean background image.
2. **Color Detection** — Every live frame is converted to HSV color space and a precise mask is created for dark blue pixels (Hue 100–130, low Value, high Saturation).
3. **Mask Refinement** — Morphological opening removes noise, dilation bridges gaps, closing fills interior holes, and Gaussian blur feathers the edges for seamless blending.
4. **Compositing** — The dark blue region in the live frame is replaced pixel-by-pixel with the stored background using alpha blending.

---

## Requirements

- Python 3.8+
- Webcam

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python invisible_cloak.py
```

**Step 1 — Background capture (~2 s):**
- Keep the scene **completely clear** (no dark blue objects in frame).
- A progress bar appears: `Capturing background: XX%`.

**Step 2 — Live effect:**
- Bring a **dark blue** cloth, shirt, cardboard, etc. in front of the camera.
- It becomes fully invisible, showing the background through it.

### Controls

| Key | Action |
|-----|--------|
| `ESC` | Exit application |

### Debug Windows

| Window | Description |
|--------|-------------|
| `Invisible Cloak` | Main composited output |
| `Mask` | Binary mask of detected dark blue regions |

---

## HSV Tuning

The detection range is defined at the top of `invisible_cloak.py`:

```python
DARK_BLUE_LOWER = np.array([100,  80,  30])
DARK_BLUE_UPPER = np.array([130, 255, 130])
```

- **Hue 100–130**: True blue to dark blue (avoids cyan < 100, purple > 130)
- **Saturation 80–255**: Saturated colors only (avoids grays)
- **Value 30–130**: Dark tones only (avoids bright blues like sky blue)

Adjust these values if your cloth color isn't detected correctly or if false positives appear.

---

## Tips for Best Results

- Use a **uniformly dark blue** cloth with no patterns.
- Ensure **even, consistent lighting** — shadows can affect detection.
- Keep the **background static** during the capture phase.
- Run indoors under normal room lighting for most consistent results.

---

## Project Structure

```
Invisible-Cloak-project/
├── invisible_cloak.py   # Main application
├── requirements.txt     # Dependencies
└── README.md            # This file
```
>>>>>>> 16ff6e9 (initial commit)
