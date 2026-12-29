# -*- coding: utf-8 -*-
"""Production entry point used on hosts that run a Python file directly (e.g. Discloud: MAIN=server.py).

Starts gunicorn programmatically on 0.0.0.0:$PORT (default 8080).
`gunicorn -b 0.0.0.0:$PORT app:app` and `bash start.sh` work too.
"""

import os

from gunicorn.app.base import BaseApplication

from app import app as flask_app


class _Server(BaseApplication):
    def __init__(self, application, options=None):
        self.options = options or {}
        self.application = application
        super().__init__()

    def load_config(self):
        port = int(os.environ.get("PORT", "8080"))
        defaults = {
            "bind": "0.0.0.0:%d" % port,
            "workers": int(os.environ.get("WEB_CONCURRENCY", "2")),
            "timeout": 60,
            "accesslog": "-",
            "errorlog": "-",
        }
        for key, value in defaults.items():
            if key not in self.options:
                self.cfg.set(key, value)
        for key, value in self.options.items():
            self.cfg.set(key, value)

    def load(self):
        return self.application


if __name__ == "__main__":
    _Server(flask_app).run()
