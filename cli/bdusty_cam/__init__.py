"""bdusty-cam: the `bdusty cam` command (camera config, secrets, bundling, OTA staging).

Stdlib only. Installed on its own it is the `bdusty-cam` command; installed next
to the bdusty core it is also `bdusty cam`, through the `bdusty.plugins` entry point.
"""
from .plugin import register

__all__ = ['register']
__version__ = '0.1.0'
