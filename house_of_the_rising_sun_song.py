# House of the Rising Sun - Note Sequence
# Traditional Folk Song (Made famous by The Animals)
# Arranged for keyboard piano (C4-E5 range)

# Note format:
# - Single notes: "1", "2", "^1" (for sharps)
# - Chords: ["1", "4", "6"]
# - Duration in seconds

# House of the Rising Sun at ~65 BPM (slow and soulful)
# Using 6/8 time feel

HOUSE_OF_THE_RISING_SUN_NOTES = [
    # Intro - Arpeggiated Am chord
    {"note": "6", "duration": 0.4},
    {"note": "1", "duration": 0.4},
    {"note": "6", "duration": 0.4},
    {"note": "8", "duration": 0.4},
    {"note": "1", "duration": 0.4},
    {"note": "8", "duration": 0.4},
    {"rest": True, "duration": 0.3},
    
    # Verse 1: "There is a house in New Orleans"
    {"note": "6", "duration": 0.6},
    {"note": "8", "duration": 0.4},
    {"note": "9", "duration": 0.4},
    {"note": "8", "duration": 0.6},
    {"note": "6", "duration": 0.4},
    {"note": "5", "duration": 0.4},
    {"note": "4", "duration": 0.8},
    {"rest": True, "duration": 0.4},
    
    # "They call the Rising Sun"
    {"note": "6", "duration": 0.6},
    {"note": "8", "duration": 0.4},
    {"note": "9", "duration": 0.4},
    {"note": "0", "duration": 0.8},
    {"rest": True, "duration": 0.3},
    {"note": "9", "duration": 0.4},
    {"note": "8", "duration": 0.8},
    {"rest": True, "duration": 0.4},
    
    # "And it's been the ruin of many a"
    {"note": "6", "duration": 0.6},
    {"note": "8", "duration": 0.4},
    {"note": "9", "duration": 0.4},
    {"note": "8", "duration": 0.6},
    {"note": "6", "duration": 0.4},
    {"note": "5", "duration": 0.4},
    {"note": "4", "duration": 0.6},
    {"rest": True, "duration": 0.3},
    
    # "poor boy, and God I know I'm one"
    {"note": "2", "duration": 0.5},
    {"note": "4", "duration": 0.4},
    {"note": "5", "duration": 0.4},
    {"note": "6", "duration": 1.0},
    {"rest": True, "duration": 0.8},
    
    # Interlude
    {"note": "6", "duration": 0.4},
    {"note": "8", "duration": 0.4},
    {"note": "6", "duration": 0.4},
    {"rest": True, "duration": 0.4},
    
    # Verse 2: "My mother was a tailor"
    {"note": "6", "duration": 0.6},
    {"note": "8", "duration": 0.4},
    {"note": "9", "duration": 0.4},
    {"note": "8", "duration": 0.6},
    {"note": "6", "duration": 0.4},
    {"note": "5", "duration": 0.4},
    {"note": "4", "duration": 0.8},
    {"rest": True, "duration": 0.4},
    
    # "She sewed my new blue jeans"
    {"note": "6", "duration": 0.6},
    {"note": "8", "duration": 0.4},
    {"note": "9", "duration": 0.4},
    {"note": "0", "duration": 0.8},
    {"rest": True, "duration": 0.3},
    {"note": "9", "duration": 0.4},
    {"note": "8", "duration": 0.8},
    {"rest": True, "duration": 0.4},
    
    # "My father was a gamblin' man"
    {"note": "6", "duration": 0.6},
    {"note": "8", "duration": 0.4},
    {"note": "9", "duration": 0.4},
    {"note": "8", "duration": 0.6},
    {"note": "6", "duration": 0.4},
    {"note": "5", "duration": 0.4},
    {"note": "4", "duration": 0.6},
    {"rest": True, "duration": 0.3},
    
    # "Down in New Orleans"
    {"note": "2", "duration": 0.5},
    {"note": "4", "duration": 0.4},
    {"note": "5", "duration": 0.4},
    {"note": "6", "duration": 1.0},
    {"rest": True, "duration": 0.8},
    
    # Bridge with chords
    {"chord": ["6", "8", "1"], "duration": 0.8},
    {"rest": True, "duration": 0.3},
    {"chord": ["1", "4", "6"], "duration": 0.8},
    {"rest": True, "duration": 0.3},
    
    # Verse 3: "Now the only thing a gambler needs"
    {"note": "6", "duration": 0.6},
    {"note": "8", "duration": 0.4},
    {"note": "9", "duration": 0.4},
    {"note": "8", "duration": 0.6},
    {"note": "6", "duration": 0.4},
    {"note": "5", "duration": 0.4},
    {"note": "4", "duration": 0.8},
    {"rest": True, "duration": 0.4},
    
    # "Is a suitcase and a trunk"
    {"note": "6", "duration": 0.6},
    {"note": "8", "duration": 0.4},
    {"note": "9", "duration": 0.4},
    {"note": "0", "duration": 0.8},
    {"rest": True, "duration": 0.3},
    {"note": "9", "duration": 0.4},
    {"note": "8", "duration": 0.8},
    {"rest": True, "duration": 0.4},
    
    # "And the only time he's satisfied"
    {"note": "6", "duration": 0.6},
    {"note": "8", "duration": 0.4},
    {"note": "9", "duration": 0.4},
    {"note": "8", "duration": 0.6},
    {"note": "6", "duration": 0.4},
    {"note": "5", "duration": 0.4},
    {"note": "4", "duration": 0.6},
    {"rest": True, "duration": 0.3},
    
    # "Is when he's on a drunk"
    {"note": "2", "duration": 0.5},
    {"note": "4", "duration": 0.4},
    {"note": "5", "duration": 0.4},
    {"note": "6", "duration": 1.0},
    {"rest": True, "duration": 0.8},
    
    # Climactic section with emotion
    {"note": "8", "duration": 0.5},
    {"note": "9", "duration": 0.5},
    {"note": "0", "duration": 0.6},
    {"rest": True, "duration": 0.3},
    
    # Final verse: "Oh mother tell your children"
    {"note": "6", "duration": 0.6},
    {"note": "8", "duration": 0.4},
    {"note": "9", "duration": 0.4},
    {"note": "8", "duration": 0.6},
    {"note": "6", "duration": 0.4},
    {"note": "5", "duration": 0.4},
    {"note": "4", "duration": 0.8},
    {"rest": True, "duration": 0.4},
    
    # "Not to do what I have done"
    {"note": "6", "duration": 0.6},
    {"note": "8", "duration": 0.4},
    {"note": "9", "duration": 0.4},
    {"note": "0", "duration": 0.8},
    {"rest": True, "duration": 0.3},
    {"note": "9", "duration": 0.4},
    {"note": "8", "duration": 0.8},
    {"rest": True, "duration": 0.4},
    
    # "Spend your lives in sin and misery"
    {"note": "6", "duration": 0.6},
    {"note": "8", "duration": 0.4},
    {"note": "9", "duration": 0.4},
    {"note": "8", "duration": 0.6},
    {"note": "6", "duration": 0.4},
    {"note": "5", "duration": 0.4},
    {"note": "4", "duration": 0.6},
    {"rest": True, "duration": 0.3},
    
    # "In the House of the Rising Sun"
    {"note": "2", "duration": 0.5},
    {"note": "4", "duration": 0.4},
    {"note": "5", "duration": 0.4},
    {"note": "6", "duration": 0.8},
    {"note": "8", "duration": 0.6},
    {"note": "6", "duration": 1.2},
    {"rest": True, "duration": 0.5},
    
    # Final outro - descending
    {"note": "8", "duration": 0.5},
    {"note": "6", "duration": 0.5},
    {"note": "5", "duration": 0.5},
    {"note": "4", "duration": 0.6},
    {"note": "2", "duration": 0.6},
    {"note": "1", "duration": 1.5},
    
    # Final chord
    {"chord": ["6", "8", "1"], "duration": 2.0},
]

# Tempo multiplier (1.0 = normal speed, 0.7 = slower for learning, 1.3 = faster)
TEMPO_MULTIPLIER = 1.0

# Song metadata
SONG_INFO = {
    "title": "House of the Rising Sun",
    "artist": "Traditional (The Animals)",
    "difficulty": "Intermediate",
    "bpm": 65,
    "duration_approx": "90 seconds",
    "notes": "Haunting folk classic. Slow and emotional - let the notes breathe! 🌅"
}
