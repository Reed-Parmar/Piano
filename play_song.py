"""
Auto-play songs on the keyboard piano
Usage: 
    1. Start keyboard_piano.py
    2. Click on the piano window to focus it
    3. Run: python play_song.py rush_e
    4. Watch Rush E play automatically!
"""

import time
import sys
import argparse
from pynput.keyboard import Controller, Key

# Note to keyboard character mapping (matches keyboard_piano.py)
NOTE_MAP = {
    # White keys (natural notes)
    "1": "1",  # C4
    "2": "2",  # D4
    "3": "3",  # E4
    "4": "4",  # F4
    "5": "5",  # G4
    "6": "6",  # A4
    "7": "7",  # B4
    "8": "8",  # C5
    "9": "9",  # D5
    "0": "0",  # E5
    
    # Black keys (sharps) - using Space+number
    "^1": ("space", "1"),  # C#4
    "^2": ("space", "2"),  # D#4
    "^4": ("space", "4"),  # F#4
    "^5": ("space", "5"),  # G#4
    "^6": ("space", "6"),  # A#4
    "^8": ("space", "8"),  # C#5
    "^9": ("space", "9"),  # D#5
}


class SongPlayer:
    """Plays songs by simulating keyboard input"""
    
    def __init__(self, tempo_multiplier=1.0):
        self.keyboard = Controller()
        self.tempo_multiplier = tempo_multiplier
        
    def press_note(self, note_notation):
        """Press a single note (e.g., '1', '^1')"""
        if note_notation not in NOTE_MAP:
            print(f"Warning: Unknown note '{note_notation}', skipping")
            return
        
        key_combo = NOTE_MAP[note_notation]
        # Check if it's a space+number combination (tuple) or single key (string)
        if isinstance(key_combo, tuple):
            # Press space first, then the number
            self.keyboard.press(Key.space)
            time.sleep(0.01)  # Small delay
            self.keyboard.press(key_combo[1])
        else:
            self.keyboard.press(key_combo)
        
    def release_note(self, note_notation):
        """Release a single note"""
        if note_notation not in NOTE_MAP:
            return
        
        key_combo = NOTE_MAP[note_notation]
        # Check if it's a space+number combination (tuple) or single key (string)
        if isinstance(key_combo, tuple):
            # Release the number first, then space
            self.keyboard.release(key_combo[1])
            time.sleep(0.01)  # Small delay
            self.keyboard.release(Key.space)
        else:
            self.keyboard.release(key_combo)
    
    def play_note(self, note_notation, duration):
        """Play a note for a specific duration"""
        adjusted_duration = duration * self.tempo_multiplier
        self.press_note(note_notation)
        time.sleep(adjusted_duration)
        self.release_note(note_notation)
    
    def play_chord(self, notes, duration):
        """Play multiple notes simultaneously"""
        adjusted_duration = duration * self.tempo_multiplier
        
        # Press all notes at once
        for note in notes:
            self.press_note(note)
        
        # Hold for duration
        time.sleep(adjusted_duration)
        
        # Release all notes
        for note in notes:
            self.release_note(note)
    
    def play_song(self, song_data, countdown=3):
        """Play an entire song from note data"""
        print(f"\nStarting playback in {countdown} seconds...")
        print("Make sure the piano window is focused!")
        
        for i in range(countdown, 0, -1):
            print(f"{i}...")
            time.sleep(1)
        
        print("🎵 Playing! 🎵\n")
        
        for i, note_data in enumerate(song_data):
            # Check if it's a rest
            if note_data.get("rest"):
                duration = note_data["duration"]
                print(f"[{i+1}/{len(song_data)}] Rest ({duration}s)")
                time.sleep(duration * self.tempo_multiplier)
            # Check if it's a chord
            elif "chord" in note_data:
                notes = note_data["chord"]
                duration = note_data["duration"]
                print(f"[{i+1}/{len(song_data)}] Chord: {notes} ({duration}s)")
                self.play_chord(notes, duration)
            # Single note
            else:
                note = note_data["note"]
                duration = note_data["duration"]
                print(f"[{i+1}/{len(song_data)}] Note: {note} ({duration}s)")
                self.play_note(note, duration)
            
            # Small gap between notes for clarity
            time.sleep(0.01)
        
        print("\n✨ Playback complete! ✨")


def load_song(song_name):
    """Load a song file by name"""
    try:
        song_lower = song_name.lower().replace("_", "").replace(" ", "")
        
        if song_lower in ["rushe", "rush_e"]:
            from rush_e import RUSH_E_NOTES, TEMPO_MULTIPLIER, SONG_INFO
            return RUSH_E_NOTES, TEMPO_MULTIPLIER, SONG_INFO
        elif song_lower in ["pinkpanther", "pink_panther", "panther"]:
            from pink_panther import PINK_PANTHER_NOTES, TEMPO_MULTIPLIER, SONG_INFO
            return PINK_PANTHER_NOTES, TEMPO_MULTIPLIER, SONG_INFO
        elif song_lower in ["houseoftherisingsun", "risingsun", "house"]:
            from house_of_the_rising_sun_song import HOUSE_OF_THE_RISING_SUN_NOTES, TEMPO_MULTIPLIER, SONG_INFO
            return HOUSE_OF_THE_RISING_SUN_NOTES, TEMPO_MULTIPLIER, SONG_INFO
        else:
            print(f"Error: Song '{song_name}' not found")
            print("Available songs: rush_e, pink_panther, house_of_the_rising_sun")
            return None, None, None
    except ImportError as e:
        print(f"Error loading song: {e}")
        return None, None, None


def main():
    parser = argparse.ArgumentParser(
        description="Auto-play songs on keyboard piano",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python play_song.py rush_e              # Play Rush E at normal speed
  python play_song.py pink_panther        # Play Pink Panther theme
  python play_song.py house_of_the_rising_sun  # Play House of the Rising Sun
  python play_song.py rush_e --tempo 0.5  # Play at half speed (practice mode)
  python play_song.py rush_e --tempo 2.0  # Play at double speed (challenge!)
  python play_song.py house_of_the_rising_sun --tempo 0.8 # Slower for emotion

Notes:
  - Make sure keyboard_piano.py is running first
  - Click on the piano window to focus it before the countdown ends
  - The script will simulate keypresses automatically
        """
    )
    
    parser.add_argument(
        "song",
        help="Name of the song to play (e.g., rush_e, pink_panther)"
    )
    
    parser.add_argument(
        "--tempo",
        type=float,
        default=None,
        help="Tempo multiplier (1.0=normal, 0.5=half speed, 2.0=double speed)"
    )
    
    parser.add_argument(
        "--countdown",
        type=int,
        default=3,
        help="Countdown time in seconds (default: 3)"
    )
    
    args = parser.parse_args()
    
    # Load the song
    print(f"Loading song: {args.song}")
    song_data, default_tempo, song_info = load_song(args.song)
    
    if song_data is None:
        return
    
    # Use custom tempo if provided, otherwise use song's default
    tempo = args.tempo if args.tempo is not None else default_tempo
    
    # Print song info
    if song_info:
        print(f"\n{'='*50}")
        print(f"🎵 {song_info.get('title', 'Unknown')} - {song_info.get('artist', 'Unknown')}")
        print(f"Difficulty: {song_info.get('difficulty', 'Unknown')}")
        print(f"BPM: {song_info.get('bpm', 'Unknown')}")
        print(f"Duration: ~{song_info.get('duration_approx', 'Unknown')}")
        if 'notes' in song_info:
            print(f"Note: {song_info['notes']}")
        print(f"Tempo: {tempo}x")
        print(f"{'='*50}")
    
    # Create player and play
    player = SongPlayer(tempo_multiplier=tempo)
    
    print("\n⚠️  IMPORTANT: Click on the Keyboard Piano window NOW!")
    print("    The script will start playing after the countdown.\n")
    
    try:
        player.play_song(song_data, countdown=args.countdown)
    except KeyboardInterrupt:
        print("\n\n⏹️  Playback stopped by user")
    except Exception as e:
        print(f"\n❌ Error during playback: {e}")

if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("Usage: python play_song.py <song_name>")
        print("\nAvailable songs:")
        print("  - rush_e                  : Rush E by Sheet Music Boss")
        print("  - pink_panther            : Pink Panther Theme by Henry Mancini")
        print("  - house_of_the_rising_sun : House of the Rising Sun (Traditional)")
        print("\nExamples:")
        print("  python play_song.py rush_e")
        print("  python play_song.py pink_panther --tempo 0.8")
        print("  python play_song.py house_of_the_rising_sun")
        print("\nFor more options: python play_song.py --help")
    else:
        main()
