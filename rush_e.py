# Rush E - Note Sequence
# Simplified arrangement for keyboard piano (C4-E5 range)
# This is a playable version of Rush E adapted to your 10-key + sharps piano

# Note format:
# - Single notes: "1", "2", "^1" (for sharps)
# - Chords: ["1", "4", "6"]
# - Duration in seconds (adjusted for Rush E's fast tempo)

# Rush E at ~200 BPM (0.3 seconds per beat, 0.15 per eighth note)

RUSH_E_NOTES = [
    # Intro - Fast ascending run (iconic opening)
    {"note": "2", "duration": 0.08},
    {"note": "4", "duration": 0.08},
    {"note": "5", "duration": 0.08},
    {"note": "6", "duration": 0.08},
    {"note": "8", "duration": 0.08},
    {"note": "9", "duration": 0.12},
    
    # Main theme phrase 1
    {"note": "2", "duration": 0.15},
    {"note": "4", "duration": 0.15},
    {"note": "2", "duration": 0.15},
    {"note": "1", "duration": 0.15},
    {"note": "2", "duration": 0.15},
    {"note": "4", "duration": 0.15},
    {"note": "5", "duration": 0.3},
    
    # Phrase 2 - with sharps
    {"note": "5", "duration": 0.15},
    {"note": "6", "duration": 0.15},
    {"note": "5", "duration": 0.15},
    {"note": "^4", "duration": 0.15},
    {"note": "5", "duration": 0.15},
    {"note": "6", "duration": 0.15},
    {"note": "8", "duration": 0.3},
    
    # Fast descending run
    {"note": "9", "duration": 0.08},
    {"note": "8", "duration": 0.08},
    {"note": "6", "duration": 0.08},
    {"note": "5", "duration": 0.08},
    {"note": "4", "duration": 0.08},
    {"note": "2", "duration": 0.08},
    {"note": "1", "duration": 0.2},
    
    # Build up section
    {"note": "1", "duration": 0.15},
    {"note": "2", "duration": 0.15},
    {"note": "4", "duration": 0.15},
    {"note": "5", "duration": 0.15},
    {"note": "6", "duration": 0.15},
    {"note": "8", "duration": 0.15},
    {"note": "9", "duration": 0.15},
    {"note": "0", "duration": 0.3},
    
    # Chord section (Rush E's signature dense chords)
    {"chord": ["1", "4", "6"], "duration": 0.2},
    {"chord": ["2", "5", "8"], "duration": 0.2},
    {"chord": ["4", "6", "9"], "duration": 0.2},
    {"chord": ["5", "8", "0"], "duration": 0.4},
    
    # Fast chromatic run with sharps
    {"note": "1", "duration": 0.06},
    {"note": "^1", "duration": 0.06},
    {"note": "2", "duration": 0.06},
    {"note": "^2", "duration": 0.06},
    {"note": "4", "duration": 0.06},
    {"note": "^4", "duration": 0.06},
    {"note": "5", "duration": 0.06},
    {"note": "^5", "duration": 0.06},
    {"note": "6", "duration": 0.06},
    {"note": "^6", "duration": 0.06},
    
    # Climactic phrase
    {"note": "8", "duration": 0.15},
    {"note": "9", "duration": 0.15},
    {"note": "0", "duration": 0.15},
    {"note": "9", "duration": 0.15},
    {"note": "8", "duration": 0.15},
    {"note": "6", "duration": 0.15},
    {"note": "5", "duration": 0.3},
    
    # Repeated pattern (Rush E signature)
    {"note": "2", "duration": 0.1},
    {"note": "4", "duration": 0.1},
    {"note": "2", "duration": 0.1},
    {"note": "4", "duration": 0.1},
    {"note": "2", "duration": 0.1},
    {"note": "4", "duration": 0.1},
    {"note": "5", "duration": 0.2},
    
    # More chords
    {"chord": ["1", "4", "6"], "duration": 0.15},
    {"chord": ["2", "5", "8"], "duration": 0.15},
    {"chord": ["1", "4", "6"], "duration": 0.15},
    {"chord": ["2", "5", "8"], "duration": 0.15},
    
    # Final ascending run
    {"note": "1", "duration": 0.08},
    {"note": "2", "duration": 0.08},
    {"note": "4", "duration": 0.08},
    {"note": "5", "duration": 0.08},
    {"note": "6", "duration": 0.08},
    {"note": "8", "duration": 0.08},
    {"note": "9", "duration": 0.08},
    {"note": "0", "duration": 0.12},
    
    # Big finale chords
    {"chord": ["1", "4", "6", "8"], "duration": 0.3},
    {"chord": ["2", "5", "8", "9"], "duration": 0.3},
    {"chord": ["1", "4", "6", "8"], "duration": 0.6},
]

# Tempo multiplier (1.0 = normal speed, 0.5 = half speed for practice, 2.0 = double speed)
TEMPO_MULTIPLIER = 1.0

# Song metadata
SONG_INFO = {
    "title": "Rush E",
    "artist": "Sheet Music Boss",
    "difficulty": "Advanced",
    "bpm": 200,
    "duration_approx": "15 seconds",
    "notes": "Simplified arrangement for 10-key piano. Full Rush E has many more simultaneous notes!"
}
