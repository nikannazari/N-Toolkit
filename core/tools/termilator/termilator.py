"""
termilator.py - Core logic of Termilator
"""

import os
from colorama import Fore , Style


TOOL_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(TOOL_DIR, "..", "..", ".."))

# ===========================================
# Terminal Color
# ===========================================

def info(msg):  print(f"{Fore.CYAN}{msg}{Style.RESET_ALL}")
def ok(msg):    print(f"{Fore.GREEN}✔ {msg}{Style.RESET_ALL}")
def warn(msg):  print(f"{Fore.YELLOW}⚡ {msg}{Style.RESET_ALL}")
def err(msg):   print(f"{Fore.RED}✘ {msg}{Style.RESET_ALL}")
def ok_2(msg): print(f"{Fore.GREEN}{msg}{Style.RESET_ALL}")
def warn_2(msg): print(f"{Fore.YELLOW}{msg}{Style.RESET_ALL}")
def err_2(msg): print(f"{Fore.RED}{msg}{Style.RESET_ALL}")

# ===========================================
# Main Tool Functions
# ===========================================

class Color:
    def hex_validator(self, hex):
        if len(hex) == 7 and hex[0] == "#":
            hex = hex[1:]

        elif len(hex) != 6:
            return False

        for char in hex.lower():
            if char not in "0123456789abcdef":
                return False

        return True
    
    def hex_color(self, hex_input):
        if not self.hex_validator(hex_input):
            err("Wrong Hex format")
            return
        
        hex_input = hex_input.lstrip("#").upper()
        
        r = int(hex_input[0:2] , 16)
        g = int(hex_input[2:4] , 16)
        b = int(hex_input[4:6] , 16)
        
        print(f"\n{Fore.YELLOW}[{Fore.RED}+{Fore.YELLOW}] {Fore.GREEN}Color Preview:" , f"\033[48;2;{r};{g};{b}m          \033[0m")
        print(f"{Fore.YELLOW}[{Fore.RED}+{Fore.YELLOW}] {Fore.GREEN}HEX: #{hex_input}")
        print(f"{Fore.YELLOW}[{Fore.RED}+{Fore.YELLOW}] {Fore.GREEN}RGB: ({r}, {g}, {b})")

    def color_palette(self):
        colors = {
            "Red":      ("#FF0000", (255, 0, 0)),
            "Green":    ("#00FF00", (0, 255, 0)),
            "Blue":     ("#0000FF", (0, 0, 255)),
            "Yellow":   ("#FFFF00", (255, 255, 0)),
            "Cyan":     ("#00FFFF", (0, 255, 255)),
            "Magenta":  ("#FF00FF", (255, 0, 255)),
            "White":    ("#FFFFFF", (255, 255, 255)),
            "Black":    ("#000000", (0, 0, 0)),
            "Orange":   ("#FFA500", (255, 165, 0)),
            "Purple":   ("#800080", (128, 0, 128)),
            "Pink":     ("#FFC0CB", (255, 192, 203)),
            "Brown":    ("#A52A2A", (165, 42, 42)),
            "Gray":     ("#808080", (128, 128, 128)),
            "Lime":     ("#00FF00", (0, 255, 0)),
            "Gold":     ("#FFD700", (255, 215, 0)),
            "Coral":    ("#FF7F50", (255, 127, 80)),
        }

        print(f"\n{Fore.CYAN}{Style.BRIGHT}  Color Palette{Style.RESET_ALL}")
        print(f"  {Fore.YELLOW}{'─' * 65}{Style.RESET_ALL}")

        print(
            f"  {Fore.MAGENTA}"
            f"{'NAME':<12} {'PREVIEW':<15} {'HEX':<12} {'RGB'}"
            f"{Style.RESET_ALL}"
        )

        print(f"  {Fore.YELLOW}{'─' * 65}{Style.RESET_ALL}")

        for name, (hex_code, rgb) in colors.items():
            r, g, b = rgb

            preview = f"\033[48;2;{r};{g};{b}m        \033[0m"

            print(
                f"  {Fore.GREEN}{name:<12}"
                f"{Style.RESET_ALL} {preview}   "
                f"{Fore.YELLOW}{hex_code:<12}"
                f"{Style.RESET_ALL} ({r}, {g}, {b})"
            )

        print(f"  {Fore.YELLOW}{'─' * 65}{Style.RESET_ALL}\n")
        
