class MiniURLShortener:
    def __init__(self):
        self.url_map = {}
        self.reverse_url_map = {}

    def shorten_url(self, original_url):
        if original_url in self.reverse_url_map:
            return self.reverse_url_map[original_url]

        short_url = self.generate_short_url()
        self.url_map[short_url] = original_url
        self.reverse_url_map[original_url] = short_url
        return short_url

    def generate_short_url(self):
        import uuid
        import hashlib
        unique_id = uuid.uuid4()
        hashed_id = hashlib.sha256(str(unique_id).encode()).hexdigest()[:6]
        return hashed_id

    def get_original_url(self, short_url):
        return self.url_map.get(short_url)

class MiniURLShortenerService:
    def __init__(self):
        self.shortener = MiniURLShortener()

    def shorten_url(self, original_url):
        return self.shortener.shorten_url(original_url)

    def get_original_url(self, short_url):
        return self.shortener.get_original_url(short_url)

class MiniURLShortenerController:
    def __init__(self):
        self.service = MiniURLShortenerService()

    def shorten_url(self, original_url):
        return self.service.shorten_url(original_url)

    def get_original_url(self, short_url):
        return self.service.get_original_url(short_url)

def main():
    controller = MiniURLShortenerController()
    original_url = "https://example.com/very/long/url"
    short_url = controller.shorten_url(original_url)
    print(f"Original URL: {original_url}")
    print(f"Short URL: {short_url}")
    print(f"Get Original URL: {controller.get_original_url(short_url)}")

if __name__ == "__main__":
    main()