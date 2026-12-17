# 🎹 How to Auto-Play Rush E on Your Piano

This guide shows you how to make your keyboard piano automatically play Rush E!

## 🚀 Quick Start

### Step 1: Start Your Piano
```powershell
python keyboard_piano.py
```

The piano window will open with the virtual keyboard display.

### Step 2: Run the Auto-Player
Open a **new terminal** (keep the piano running) and run:
```powershell
python play_song.py rush_e
```

### Step 3: Focus the Piano Window
**Within 3 seconds**, click on the piano window to make sure it's focused. The script will then automatically play Rush E!

## 🎮 Advanced Usage

### Play at Different Speeds

**Half Speed (Practice Mode)**
```powershell
python play_song.py rush_e --tempo 0.5
```

**Normal Speed**
```powershell
python play_song.py rush_e --tempo 1.0
```

**Double Speed (Challenge!)**
```powershell
python play_song.py rush_e --tempo 2.0
```

### Custom Countdown Time
```powershell
python play_song.py rush_e --countdown 5
```
Gives you 5 seconds to focus the piano window instead of 3.

## 📋 Complete Workflow

1. **Activate virtual environment** (if not already active)
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

2. **Start the piano** (Terminal 1)
   ```powershell
   python keyboard_piano.py
   ```

3. **Open a second terminal** (Terminal 2)
   ```powershell
   cd R:\PP\Piano
   .\.venv\Scripts\Activate.ps1
   ```

4. **Run the auto-player** (Terminal 2)
   ```powershell
   python play_song.py rush_e
   ```

5. **Click on the piano window** to focus it

6. **Watch Rush E play automatically!** 🎵

## 🎼 How It Works

The `play_song.py` script:
- Reads the Rush E note sequence from `rush_e.py`
- Uses `pynput` to simulate keyboard presses
- Presses the correct keys (1-0 and Shift+number for sharps)
- Follows the timing data to play at the right speed
- Handles both single notes and chords

The piano responds to the simulated keypresses just as if you were playing manually!

## 🛠️ Troubleshooting

### Piano Not Playing?
**Problem**: The auto-player runs but no sound/keys light up
**Solution**: Make sure the piano window is focused (clicked) before the countdown ends

### Keys Playing Wrong?
**Problem**: Wrong notes are playing
**Solution**: Ensure `keyboard_piano.py` is the latest version with pynput input handling

### Script Errors?
**Problem**: Import errors or module not found
**Solution**: Make sure you're in the correct directory and virtual environment is activated

### Too Fast/Too Slow?
**Problem**: Rush E plays at the wrong speed
**Solution**: Use the `--tempo` flag to adjust speed (0.5 = half speed, 2.0 = double speed)

## 🎨 Customization

### Create Your Own Songs

You can create new song files similar to `rush_e.py`:

```python
MY_SONG_NOTES = [
    {"note": "1", "duration": 0.3},  # Single note for 0.3 seconds
    {"note": "4", "duration": 0.3},
    {"chord": ["1", "4", "6"], "duration": 0.5},  # Chord (C major)
    {"note": "^1", "duration": 0.2},  # Sharp note (C#)
]

TEMPO_MULTIPLIER = 1.0

SONG_INFO = {
    "title": "My Song",
    "artist": "Me",
    "difficulty": "Easy",
    "bpm": 120,
    "duration_approx": "10 seconds",
}
```

Save as `my_song.py`, then update `play_song.py` to load it!

### Available Notes

**White Keys**: 1, 2, 3, 4, 5, 6, 7, 8, 9, 0  
**Black Keys (Sharps)**: ^1, ^2, ^4, ^5, ^6, ^8, ^9

## 💡 Tips

1. **Start Slow**: Use `--tempo 0.5` to see how Rush E is played
2. **Watch the Keys**: The piano window shows which keys are being pressed
3. **Learn the Pattern**: You can use this to learn how to play Rush E manually!
4. **Record It**: Use screen recording software to capture the performance
5. **Experiment**: Try different tempo values to find your favorite speed

## 🎵 About Rush E

Rush E is an infamous piano piece created by Sheet Music Boss, known for:
- Extremely fast passages
- Dense chord progressions
- Chromatic runs
- Being nearly impossible to play by humans at full speed

This simplified arrangement adapts Rush E to your 10-key piano range while maintaining the iconic melody and energy!

## 🎹 Next Steps

Want more songs? You can:
1. Create more song files (like `rush_e.py`)
2. Convert MIDI files to the note format
3. Manually transcribe your favorite songs
4. Share your song files with others!

---

**Enjoy your automated piano performance! 🎹✨**
