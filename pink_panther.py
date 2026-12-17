# Pink Panther Theme - Note Sequence
# Classic jazzy theme by Henry Mancini
# Arranged for keyboard piano (C4-E5 range)

# The Pink Panther has that iconic cool, jazzy, mysterious vibe
# Uses sharps extensively for that bluesy sound

# Note format:
# - Single notes: "1", "2", "^1" (for sharps)
# - Chords: ["1", "4", "6"]
# - Duration in seconds

# Pink Panther at ~120 BPM (0.5 seconds per beat)

PINK_PANTHER_NOTES = [
    # Iconic opening riff (doo-doo, doo-doo, doo-doo doo-doo doo-doo doo-doo)
    {"note": "1", "duration": 0.3},
    {"note": "2", "duration": 0.3},
    {"rest": True, "duration": 0.2},
    
    {"note": "^1", "duration": 0.3},
    {"note": "1", "duration": 0.3},
    {"rest": True, "duration": 0.2},
    
    {"note": "^6", "duration": 0.3},
    {"note": "^4", "duration": 0.3},
    {"rest": True, "duration": 0.3},
    
    # Second phrase
    {"note": "1", "duration": 0.3},
    {"note": "2", "duration": 0.3},
    {"rest": True, "duration": 0.2},
    
    {"note": "^1", "duration": 0.3},
    {"note": "1", "duration": 0.3},
    {"rest": True, "duration": 0.2},
    
    {"note": "^6", "duration": 0.3},
    {"note": "^4", "duration": 0.3},
    {"rest": True, "duration": 0.3},
    
    # Third phrase - variation
    {"note": "1", "duration": 0.3},
    {"note": "2", "duration": 0.3},
    {"rest": True, "duration": 0.2},
    
    {"note": "^1", "duration": 0.3},
    {"note": "1", "duration": 0.3},
    {"rest": True, "duration": 0.2},
    
    {"note": "4", "duration": 0.3},
    {"note": "2", "duration": 0.3},
    {"note": "1", "duration": 0.4},
    {"rest": True, "duration": 0.2},
    
    # Middle section - descending chromatic line
    {"note": "6", "duration": 0.25},
    {"note": "^5", "duration": 0.25},
    {"note": "5", "duration": 0.25},
    {"note": "^4", "duration": 0.25},
    {"note": "4", "duration": 0.35},
    {"rest": True, "duration": 0.2},
    
    {"note": "4", "duration": 0.25},
    {"note": "^2", "duration": 0.25},
    {"note": "2", "duration": 0.25},
    {"note": "^1", "duration": 0.25},
    {"note": "1", "duration": 0.35},
    {"rest": True, "duration": 0.3},
    
    # Return to main theme
    {"note": "1", "duration": 0.3},
    {"note": "2", "duration": 0.3},
    {"rest": True, "duration": 0.2},
    
    {"note": "^1", "duration": 0.3},
    {"note": "1", "duration": 0.3},
    {"rest": True, "duration": 0.2},
    
    {"note": "^6", "duration": 0.3},
    {"note": "^4", "duration": 0.3},
    {"rest": True, "duration": 0.3},
    
    # Jazzy walking bass line
    {"note": "1", "duration": 0.25},
    {"note": "2", "duration": 0.25},
    {"note": "4", "duration": 0.25},
    {"note": "5", "duration": 0.25},
    {"note": "6", "duration": 0.35},
    {"rest": True, "duration": 0.2},
    
    # More chromatic goodness
    {"note": "^5", "duration": 0.2},
    {"note": "5", "duration": 0.2},
    {"note": "^4", "duration": 0.2},
    {"note": "4", "duration": 0.2},
    {"note": "2", "duration": 0.3},
    {"rest": True, "duration": 0.2},
    
    # Build up with chords
    {"chord": ["1", "4"], "duration": 0.3},
    {"rest": True, "duration": 0.1},
    {"chord": ["2", "5"], "duration": 0.3},
    {"rest": True, "duration": 0.1},
    {"chord": ["4", "6"], "duration": 0.3},
    {"rest": True, "duration": 0.2},
    
    # Final phrase - iconic riff again
    {"note": "1", "duration": 0.3},
    {"note": "2", "duration": 0.3},
    {"rest": True, "duration": 0.2},
    
    {"note": "^1", "duration": 0.3},
    {"note": "1", "duration": 0.3},
    {"rest": True, "duration": 0.2},
    
    {"note": "^6", "duration": 0.3},
    {"note": "^4", "duration": 0.3},
    {"rest": True, "duration": 0.3},
    
    # Ascending line
    {"note": "1", "duration": 0.2},
    {"note": "2", "duration": 0.2},
    {"note": "4", "duration": 0.2},
    {"note": "5", "duration": 0.2},
    {"note": "6", "duration": 0.2},
    {"note": "8", "duration": 0.3},
    {"rest": True, "duration": 0.2},
    
    # Smooth jazzy ending
    {"note": "8", "duration": 0.25},
    {"note": "6", "duration": 0.25},
    {"note": "5", "duration": 0.25},
    {"note": "4", "duration": 0.25},
    {"note": "2", "duration": 0.3},
    {"note": "1", "duration": 0.6},
    
    # Final chord - mysterious ending
    {"chord": ["1", "^4", "6"], "duration": 0.8},
]

# Tempo multiplier (1.0 = normal speed, 0.5 = half speed for practice, 1.5 = faster)
TEMPO_MULTIPLIER = 1.0

# Song metadata
SONG_INFO = {
    "title": "Pink Panther Theme",
    "artist": "Henry Mancini",
    "difficulty": "Intermediate",
    "bpm": 120,
    "duration_approx": "25 seconds",
    "notes": "Cool, jazzy, and mysterious! Uses lots of sharps for that bluesy sound. 🐆"
}
