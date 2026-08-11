# Clubhouse Music Bot - Command Engine

class MusicBot:
    def __init__(self):
        self.queue = []
        self.current_song = None
        self.paused = False
        self.volume = 100

    def command(self, text):
        text = text.strip()

        if text.lower().startswith("music play "):
            song = text[11:].strip()

            if not song:
                return "❌ Please enter a song name."

            self.queue.append(song)

            if self.current_song is None:
                self.current_song = self.queue.pop(0)
                return f"🎵 Now playing: {self.current_song}"

            return f"➕ Added to queue: {song}"

        if text.lower() in ("music pause", "music stop"):
            self.paused = True
            return "⏸️ Music paused."

        if text.lower() == "music resume":
            self.paused = False
            return "▶️ Music resumed."

        if text.lower() == "music skip":
            if self.queue:
                self.current_song = self.queue.pop(0)
                return f"⏭️ Now playing: {self.current_song}"

            self.current_song = None
            return "⏭️ Queue is empty."

        if text.lower() == "music queue":
            if not self.queue:
                return "📭 Queue is empty."

            return "🎶 Queue:\n" + "\n".join(
                f"{i + 1}. {song}"
                for i, song in enumerate(self.queue)
            )

        if text.lower().startswith("music volume "):
            try:
                volume = int(text[13:])
                volume = max(0, min(100, volume))
                self.volume = volume
                return f"🔊 Volume: {volume}%"
            except ValueError:
                return "❌ Volume must be between 0 and 100."

        return "❓ Unknown command."


bot = MusicBot()

print(bot.command("Music Play Tum Hi Ho"))
print(bot.command("Music Play Agar Tum Saath Ho"))
print(bot.command("Music Queue"))
print(bot.command("Music Volume 70"))
