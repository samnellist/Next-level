"""Machine-specific paths. Edit MODELS / ASSETS on the Surface if you move things."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MODELS = os.environ.get('WWHI_MODELS', os.path.join(ROOT, 'models'))
ASSETS = os.environ.get('WWHI_ASSETS', os.path.join(ROOT, 'assets'))
FONTS = os.path.join(ASSETS, 'fonts')
OUT = os.environ.get('WWHI_OUT', os.path.join(ROOT, 'out'))
VOICE, LANG, SPEED = 'am_adam', 'en-us', 1.05
W, H, FPS = 1080, 1920, 30
