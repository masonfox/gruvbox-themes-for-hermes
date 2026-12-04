# SPDX-License-Identifier: MIT
"""Hermes Agent entrypoint for the Gruvbox theme pack.

The Desktop palettes are registered by ``desktop/plugin.js`` and the CLI/TUI
skins are plain YAML files under ``skins/``. Hermes Agent imports every
installed plugin directory through this module, so it must exist; it is inert
and registers no tools, hooks or settings.
"""


def register(ctx):
    """Satisfy Hermes Agent's plugin contract without registering capabilities."""
    del ctx
