
import os
import re
import time
import threading
import urllib.request
from urllib.parse import urlparse, unquote


class DownloadEngine:

    def __init__(self, url, folder, callback=None):
        self.url = url
        self.folder = folder
        self.callback = callback
        self.cancelled = False
        self.paused = False
        self.thread = None
        self.speed = 0

    def start(self):
        self.thread = threading.Thread(
            target=self.download,
            daemon=True
        )
        self.thread.start()

    def pause(self):
        self.paused = True

    def resume(self):
        self.paused = False

    def stop(self):
        self.cancelled = True
        self.paused = False

    def report(self, status, downloaded=0, total=0):
        if self.callback:
            self.callback(
                status, downloaded, total, self.speed
            )

    def download(self):
        path = None
        temp_path = None

        try:
            os.makedirs(self.folder, exist_ok=True)

            name = unquote(
                os.path.basename(urlparse(self.url).path)
            ) or "downloaded_file"

            name = re.sub(r'[<>:"/\\|?*]', "_", name)

            path = os.path.join(self.folder, name)
            base, ext = os.path.splitext(path)

            number = 1
            while os.path.exists(path):
                path = "{}_{}{}".format(base, number, ext)
                number += 1

            temp_path = path + ".part"

            request = urllib.request.Request(
                self.url,
                headers={"User-Agent": "Mozilla/5.0"}
            )

            self.report("Connecting")

            with urllib.request.urlopen(
                request, timeout=30
            ) as response:

                total = int(
                    response.headers.get("Content-Length", 0)
                )

                downloaded = 0
                previous_time = time.time()
                previous_bytes = 0

                with open(temp_path, "wb") as file:
                    while True:

                        if self.cancelled:
                            self.report("Cancelled")
                            return

                        while self.paused:
                            if self.cancelled:
                                self.report("Cancelled")
                                return
                            time.sleep(0.2)

                        data = response.read(65536)

                        if not data:
                            break

                        if self.cancelled:
                            self.report("Cancelled")
                            return

                        file.write(data)
                        downloaded += len(data)

                        now = time.time()
                        elapsed = now - previous_time

                        if elapsed >= 1:
                            self.speed = (
                                downloaded - previous_bytes
                            ) / elapsed

                            previous_time = now
                            previous_bytes = downloaded

                        self.report(
                            "Downloading",
                            downloaded,
                            total
                        )

            if self.cancelled:
                self.report("Cancelled")
                return

            os.rename(temp_path, path)
            self.report("Completed", downloaded, total)

        except Exception as error:
            self.report("Failed: " + str(error))

        finally:
            if self.cancelled and temp_path:
                try:
                    if os.path.exists(temp_path):
                        os.remove(temp_path)
                except OSError:
                    pass
                    
