import pyttsx3

class VoiceCoach:
    def __init__(self) -> None:
        # Memaksa menggunakan driver 'sapi5' (Standar Windows)
        try:
            self.engine = pyttsx3.init('sapi5')
        except:
            self.engine = pyttsx3.init()
            
        # Memilih suara yang ada di Windows
        voices = self.engine.getProperty('voices')
        if voices:
            # Gunakan suara pertama yang ditemukan
            self.engine.setProperty('voice', voices[0].id)
            
        self.engine.setProperty('rate', 150) # Kecepatan bicara
        self._cooldowns = {}
        print("[VoiceCoach] Engine Offline (SAPI5) siap.")

    def alert(self, issue_key: str, message: str, cooldown: float = 4.0) -> bool:
        import time
        now = time.time()
        if now - self._cooldowns.get(issue_key, 0.0) < cooldown:
            return False
        
        self._cooldowns[issue_key] = now
        
        print(f"[VOICE] Mengucapkan: {message}")
        
        # Eksekusi suara
        try:
            self.engine.say(message)
            self.engine.runAndWait()
        except Exception as e:
            print(f"Error suara: {e}")
            
        return True

    def stop(self) -> None:
        pass