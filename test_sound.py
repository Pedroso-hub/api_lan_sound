import numpy as np
import sounddevice as sd

def play_frequency(frequency, duration, sample_rate=44100):
    t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)
    
    # Explicitly force float32 data type
    wave = (0.5 * np.sin(2 * np.pi * frequency * t)).astype(np.float32)
    
    # blocksize=1024 gives ALSA a predictable buffer size to work with
    sd.play(wave, sample_rate)
    sd.wait()

# play_frequency(200, 1)