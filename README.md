# AirPointer

Control a desktop pointer with one hand and a webcam. AirPointer tracks the base of your middle finger so you can pinch without moving the pointer with your fingertips. Try the gestures in practice mode before enabling desktop input.

## Animated demonstrations

**[Watch the full reference video on YouTube](https://www.youtube.com/watch?v=ufm6tfgo-OA)** · [AirPointer gesture guide](#gesture-guide)

These clips show [xenon-19’s Gesture Controller](https://github.com/xenon-19/Gesture_Controller), as featured in [Neuro-Cursor](https://github.com/Pardhiv-Chebrolu/Neuro-Cursor). AirPointer uses different controls. Expand each example to compare the two.

<details open>
<summary><strong>01 · Neutral gesture</strong></summary>

An open palm stops the reference controller. In AirPointer, an open palm moves the pointer. Press **Space** in the preview window to pause or resume.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/9be82cfc75aa4c04fff0e12dd4de853f9d83a101/demo_media/palm.gif" alt="Gesture Controller demonstration of neutral gesture" width="711">

</details>

<details>
<summary><strong>02 · Move the cursor</strong></summary>

The reference uses a V sign. In AirPointer, move your open hand inside the tracking rectangle.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/e20edfb1f368ffa600d96bd91031942ec97cb2ab/demo_media/move%20mouse.gif" alt="Gesture Controller demonstration of move the cursor" width="711">

</details>

<details>
<summary><strong>03 · Left click</strong></summary>

The reference folds the index finger from a V sign. In AirPointer, briefly pinch your thumb and index finger, then release.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/9be82cfc75aa4c04fff0e12dd4de853f9d83a101/demo_media/left%20click.gif" alt="Gesture Controller demonstration of left click" width="711">

</details>

<details>
<summary><strong>04 · Right click</strong></summary>

The reference folds the middle finger from a V sign. In AirPointer, briefly pinch your thumb and middle finger, then release.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/9be82cfc75aa4c04fff0e12dd4de853f9d83a101/demo_media/right%20click.gif" alt="Gesture Controller demonstration of right click" width="711">

</details>

<details>
<summary><strong>05 · Double click</strong></summary>

The reference brings two fingers together. In AirPointer, enable [offline voice controls](#optional-offline-voice-controls), keep your hand open and say **double click**.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/9be82cfc75aa4c04fff0e12dd4de853f9d83a101/demo_media/double%20click.gif" alt="Gesture Controller demonstration of double click" width="711">

</details>

<details>
<summary><strong>06 · Scrolling</strong></summary>

The reference shows horizontal and vertical scrolling. AirPointer supports vertical scrolling. Pinch your thumb and ring finger and move your hand up or down.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/9be82cfc75aa4c04fff0e12dd4de853f9d83a101/demo_media/Scrolling.gif" alt="Gesture Controller demonstration of scrolling" width="711">

</details>

<details>
<summary><strong>07 · Drag and drop</strong></summary>

The reference uses a fist. In AirPointer, hold a thumb–index pinch for at least **0.45 seconds**, move the item and release.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/9be82cfc75aa4c04fff0e12dd4de853f9d83a101/demo_media/drag%20and%20drop.gif" alt="Gesture Controller demonstration of drag and drop" width="711">

</details>

<details>
<summary><strong>08 · Select multiple items</strong></summary>

In AirPointer, start a thumb–index drag over empty space and draw a selection rectangle in an app that supports it.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/9be82cfc75aa4c04fff0e12dd4de853f9d83a101/demo_media/multiple%20item%20selection.gif" alt="Gesture Controller demonstration of select multiple items" width="711">

</details>

<details>
<summary><strong>09 · Volume control · reference only</strong></summary>

The reference uses a vertical pinch movement to change system volume. AirPointer does not control volume.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/9be82cfc75aa4c04fff0e12dd4de853f9d83a101/demo_media/Volume%20control.gif" alt="Gesture Controller demonstration of volume control" width="711">

</details>

<details>
<summary><strong>10 · Brightness control · reference only</strong></summary>

The reference uses a horizontal pinch movement to change display brightness. AirPointer does not control brightness.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/9be82cfc75aa4c04fff0e12dd4de853f9d83a101/demo_media/Brigntness%20Control.gif" alt="Gesture Controller demonstration of brightness control" width="711">

</details>

## Get started on Windows

Use Python 3.11 or 3.12 (64-bit), a webcam and a desktop session. Download the [project ZIP](https://github.com/kantamani67/AirPointer/archive/refs/heads/main.zip), extract it and open PowerShell in the folder containing `airpointer.py`.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe airpointer.py
```

Replace `-3.12` with `-3.11` if needed. The first launch shows a mirrored camera preview and logs gestures on screen. It leaves your system mouse alone. If another camera opens, append `--camera 1`.

## Gesture guide

Hold one open hand in view. Move the base of your middle finger inside the outlined rectangle. Separate your thumb from all fingertips between gestures.

| Action | Gesture |
| --- | --- |
| Move | Move your open hand across the rectangle |
| Left click | Briefly pinch thumb and index, then release |
| Right click | Briefly pinch thumb and middle finger, then release |
| Drag | Hold the index pinch for 0.45 seconds, move your hand, then release |
| Scroll | Pinch thumb and ring finger and move vertically |

Short clicks take 75–449 milliseconds. The pointer holds still during a short pinch. An open hand rearms the controller after tracking loss.

## Enable desktop control

```powershell
.\.venv\Scripts\python.exe airpointer.py --live
```

Live mode starts paused. Focus the camera window and press **Space** to resume or pause. **Q** or **Esc** exits while that window has focus. If another application takes focus, use Alt+Tab to return. Moving the physical mouse to a screen corner triggers PyAutoGUI's fail-safe on its next pointer action. Tracking loss releases a held drag. Use the primary monitor.

## Optional offline voice controls

Download a small English model from [Vosk](https://alphacephei.com/vosk/models) and extract it under `models`. Point the command at the folder containing `am` and `conf`.

```powershell
.\.venv\Scripts\python.exe -m pip install -r voice-requirements.txt
.\.venv\Scripts\python.exe airpointer.py --voice models\vosk-model-small-en-us-0.15
```

Add `--live` after practice. Say **pause**, **resume** or **stop** to control the session. With the open hand tracked, say **click**, **right click**, **double click**, **scroll up** or **scroll down**. Use a microphone supporting 16 kHz mono input. Linux installations also need PortAudio. A restricted vocabulary can misinterpret background speech. Leave voice disabled in noisy settings.

Camera frames and audio are processed locally. The app does not save recordings. Voice mode keeps listening while paused so it can recognize resume. Exit to close both devices.

## How it works

MediaPipe Hands provides 21 landmarks. The controller divides each fingertip gap by palm width, starts a pinch below 0.30 and ends it above 0.48. Separate thresholds reduce repeated clicks when a hand shakes. Exponential smoothing reduces pointer jitter. OpenCV draws the preview, and PyAutoGUI sends actions only in live mode.

Run the hardware-independent tests from the project root.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

The tests cover gesture timing, scroll direction, tracking loss, practice mode, button release and voice command mapping. Camera, microphone and actual cursor behavior require a local desktop check.

## Project background

An independent implementation inspired by the interaction concept in [Gesture Controlled Virtual Mouse](https://github.com/Viral-Doshi/Gesture-Controlled-Virtual-Mouse). AirPointer has its own gesture logic, offline command set and tests.

[GitHub · @kantamani67](https://github.com/kantamani67)
