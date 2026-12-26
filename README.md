# 🧩 GestureMind – AI-Powered Hand Gesture Puzzle Solver

GestureMind is an interactive AI-powered puzzle game that uses real-time hand gesture recognition to solve a 3×3 sliding puzzle. It captures an image through the webcam and transforms it into a puzzle that users can solve using simple hand gestures.

## ✨ Features

- **Live Webcam Capture:** Capture your photo directly through your webcam.
- **AI Hand Tracking:** Detect and track hand landmarks using MediaPipe.
- **Gesture-Based Controls:** Move puzzle tiles using thumb and index finger pinching gestures.
- **A* Pathfinding Algorithm:** Get hints to help solve the puzzle.
- **Animated Victory Screen:** Enjoy a celebration with animated confetti when the puzzle is solved.
- **Game Timer:** Track the time taken to complete the puzzle.

## 🛠️ Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy
- A* Search Algorithm

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/GestureMind.git
```

### 2. Navigate to the project folder

```bash
cd GestureMind
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install opencv-python mediapipe numpy
```

### 6. Run the application

```bash
python gesture_puzzle.py
```

**Note:** A working webcam is required to use GestureMind.

## 🎮 Controls

| Key / Gesture | Action |
|---|---|
| C | Capture webcam photo |
| Pinch | Select a puzzle tile |
| Move and release | Move the selected tile into the adjacent empty space |
| H | Get a puzzle hint |
| Q | Quit the application |

## 🧠 How It Works

1. The application opens the webcam.
2. The user presses C to capture a photo.
3. The captured image is divided into nine puzzle tiles.
4. The tiles are shuffled using valid moves to maintain puzzle solvability.
5. MediaPipe detects the user's hand landmarks in real time.
6. Pinching gestures allow the user to move adjacent tiles.
7. The A* algorithm provides hints for solving the puzzle.
8. Once the puzzle is completed, an animated victory screen displays the completion time.

## 📂 Project Structure

```text
GestureMind/
│
├── gesture_puzzle.py
├── solver.py
├── README.md
├── .gitignore
└── .venv/             # Local environment (not uploaded)
```

## 🚀 Future Improvements

- Add a professional start screen.
- Add difficulty levels.
- Add restart and play-again options.
- Improve gesture recognition and user interaction.
- Add more puzzle layouts.

## 👨‍💻 Developer

**K. Charan Teja**

B.Tech – Computer Science and Engineering

---

⭐ If you find this project interesting, consider giving the repository a star!