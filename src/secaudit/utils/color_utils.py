"""Color utilities for terminal output."""

try:
    from colorama import Fore, Style, init
    init()
    COLORAMA_AVAILABLE = True
except ImportError:
    COLORAMA_AVAILABLE = False
    Fore = type('Fore', (), {attr: '' for attr in ['RED', 'GREEN', 'YELLOW', 'BLUE', 'CYAN', 'RESET']})
    Style = type('Style', (), {'RESET_ALL': ''})


def colorize(text: str, color: str) -> str:
    """Colorize text for terminal."""
    if not COLORAMA_AVAILABLE:
        return text
    
    color_map = {
        'red': Fore.RED,
        'green': Fore.GREEN,
        'yellow': Fore.YELLOW,
        'blue': Fore.BLUE,
        'cyan': Fore.CYAN,
    }
    
    color_code = color_map.get(color.lower(), '')
    return f"{color_code}{text}{Style.RESET_ALL}"

