"""
termilator.py - Core logic of Termilator
"""

import os
import sys
import time
import re
import shlex
import pyfiglet
import random
import shutil
import subprocess
from pathlib import Path
from colorama import Fore , Style
import pyperclip
from src.services.custom_input import CustomInput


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
        

class ASCII:
    def __init__(self):
        self.fonts = pyfiglet.FigletFont.getFonts()
        self.famous_fonts = ['standard' , 'slant' , 'big' , 'small' , 'block' , 'banner' , 'digital' , 'doom' , 'shadow' , 'smslant']

    def ascii_help(self):
        print(f"\n{Fore.CYAN}{Style.BRIGHT}╔══════════════════════════════════════════════╗")
        print(f"║              ASCII ART GENERATOR             ║")
        print(f"╠══════════════════════════════════════════════╣{Style.RESET_ALL}")
        print(f"{Fore.CYAN}║                                              ║")
        print(f"║  {Fore.YELLOW}1.{Fore.GREEN} Generate ASCII Art                       {Fore.CYAN}║")
        print(f"║  {Fore.YELLOW}2.{Fore.GREEN} List Famous Available Fonts              {Fore.CYAN}║")
        print(f"║  {Fore.YELLOW}3.{Fore.GREEN} List All Available Fonts                 {Fore.CYAN}║")
        print(f"║  {Fore.YELLOW}4.{Fore.GREEN} Random Font                              {Fore.CYAN}║")
        # print(f"║  {Fore.YELLOW}5.{Fore.GREEN} Text Alignment                           {Fore.CYAN}║")
        print(f"║  {Fore.YELLOW}5.{Fore.GREEN} Save ASCII Art                           {Fore.CYAN}║")
        print(f"║                                              ║")
        print(f"║  {Fore.YELLOW}0.{Fore.RED} Back                                     {Fore.CYAN}║")
        print(f"╚══════════════════════════════════════════════╝{Style.RESET_ALL}")

    def generate_ascii(self):
        prompt = f"{Fore.MAGENTA}text{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        user_input = input(prompt)
        
        prompt = f"{Fore.MAGENTA}font{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        user_font = input(prompt)
        
        if user_font not in self.fonts:
            err("Font is not available")
            warn("Type 2 for list of fonts")
            return
        
        text = pyfiglet.figlet_format(user_input, font=user_font)
        
        prompt = f"{Fore.MAGENTA}align [left,right,center]{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        user_alignment = input(prompt)
        print(self.align_ascii(text , user_alignment))

    def list_famous_fonts(self):
        print(f"\n{Fore.CYAN}{Style.BRIGHT}  Available ASCII Fonts{Style.RESET_ALL}")
        print(f"  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")

        for index, font in enumerate(self.famous_fonts, start=1):
            print(
                f"  {Fore.YELLOW}[{Fore.RED}{index:02}{Fore.YELLOW}] "
                f"{Fore.GREEN}{font}{Style.RESET_ALL}"
            )

        print(f"  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}[{Fore.RED}+{Fore.CYAN}] {Fore.GREEN}Total Fonts: {Fore.YELLOW}{len(self.famous_fonts)}{Style.RESET_ALL}\n")
     
    def list_all_fonts(self):
        print(f"\n{Fore.CYAN}{Style.BRIGHT}  Available ASCII Fonts{Style.RESET_ALL}")
        print(f"  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")

        for index, font in enumerate(self.fonts, start=1):
            print(
                f"  {Fore.YELLOW}[{Fore.RED}{index:02}{Fore.YELLOW}] "
                f"{Fore.GREEN}{font}{Style.RESET_ALL}"
            )

        print(f"  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}[{Fore.RED}+{Fore.CYAN}] {Fore.GREEN}Total Fonts: {Fore.YELLOW}{len(self.fonts)}{Style.RESET_ALL}\n")

    def random_font(self):
        font = random.choice(self.fonts)
        print(f"{Fore.GREEN}{font}{Style.RESET_ALL}")

    def save_ascii(self):
        prompt = f"{Fore.MAGENTA}text{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        user_input = input(prompt)
        
        prompt = f"{Fore.MAGENTA}font{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        user_font = input(prompt)
        
        if user_font not in self.fonts:
            err("Font is not available")
            warn("Type 2 for list of fonts")
            return
        
        text = pyfiglet.figlet_format(user_input, font=user_font)
        
        prompt = f"{Fore.MAGENTA}align [left,right,center]{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        user_alignment = input(prompt)
        text = self.align_ascii(text , user_alignment)
        
        print(text)
        
        prompt = f"{Fore.MAGENTA}path to save file{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        path = input(prompt)
        path = Path(path)
        
        if path.is_file():
            err("File already exists")
            return
        
        try:
            path.write_text(text, encoding="utf-8")
            print(f"{Fore.YELLOW}[{Fore.RED}+{Fore.YELLOW}] {Fore.GREEN}File saved successfully!")
        except OSError as e:
            err(f"Could not save file: {e}")
    
    def align_ascii(self, text, alignment="center"):
        width = shutil.get_terminal_size().columns

        if alignment == "left":
            return text.ljust(width)

        elif alignment == "center":
            return "\n".join(line.center(width) for line in text.splitlines())

        elif alignment == "right":
            return "\n".join(line.rjust(width) for line in text.splitlines())

        else:
            err("Invalid alignment")
            return text
    
    def start(self):
        termilator_input = CustomInput()
    
        while True:
            try:
                prompt = f"{Fore.MAGENTA}ascii{Style.RESET_ALL}{Fore.YELLOW} >>> {Style.RESET_ALL}"
                    
                user_input = termilator_input.get_input(prompt).strip()
            except (EOFError, KeyboardInterrupt):
                print(f"\n{Fore.CYAN}  Returning to Tool...{Style.RESET_ALL}\n")
                return True

            if not user_input:
                continue
            
            parts = shlex.split(user_input)
            command = parts[0].lower()
            
            if command in ["exit" , "quit" , "q" , "0"]:
                print(f"\n{Fore.CYAN}  Returning to Tool...{Style.RESET_ALL}\n")
                return True
            
            if command in ["help" , "?"]:
                self.ascii_help()
                continue
            
            if command == "clear":
                os.system("clear" if os.name == "posix" else "cls")    
                continue
            
            if command == "1":
                self.generate_ascii()
                
            elif command == "2":
                self.list_famous_fonts()

            elif command == "3":
                self.list_all_fonts()
                
            elif command == "4":
                self.random_font()
                
            elif command == "5":
                self.save_ascii()    


class Banner_Creator:
    def create_banner(self):
        prompt = f"{Fore.MAGENTA}Banner Title{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.banner_title = input(prompt)

        prompt = f"{Fore.MAGENTA}Banner Subtitle{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.banner_subtitle = input(prompt)

        prompt = f"{Fore.MAGENTA}Description (optional){Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.banner_description = input(prompt)

        prompt = f"{Fore.MAGENTA}Author (optional){Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.banner_author = input(prompt)

        prompt = f"{Fore.MAGENTA}Version (optional){Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.banner_version = input(prompt)

        # Banner Style
        prompt = f"{Fore.MAGENTA}Banner Style{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.banner_style = input(prompt)

        if self.banner_style not in [
            "Classic", "Simple", "Rounded", "ASCII", "Custom"
        ]:
            err("Style not found in available styles")
            warn("Type 2 to see available styles")
            return

        # Border Type
        prompt = f"{Fore.MAGENTA}Border Type{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.banner_border = input(prompt)

        if self.banner_border not in [
            "Single", "Double", "Rounded", "Heavy", "ASCII", "None"
        ]:
            err("Border type not found in available border types")
            warn("Type 3 to see available border types")
            return

        # Width
        prompt = f"{Fore.MAGENTA}Banner Width (default: 50){Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        width = input(prompt)

        self.banner_width = int(width) if width else 50

        # Alignment
        prompt = f"{Fore.MAGENTA}Banner Alignment{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.banner_alignment = input(prompt)

        if self.banner_alignment not in ["Right", "Left", "Center"]:
            err("Banner alignment is not available")
            warn("Please enter Right, Left or Center")
            return

        # Color
        prompt = f"{Fore.MAGENTA}Banner Color{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.banner_color = input(prompt)

        if self.banner_color not in [
            "Cyan", "Green", "Red", "Yellow",
            "Magenta", "Blue", "White", "Custom HEX"
        ]:
            err("Banner color is not available")
            warn("Type 5 for help")
            return

        # Custom HEX
        self.banner_color_hex = None

        if self.banner_color == "Custom HEX":
            prompt = f"{Fore.MAGENTA}HEX Color{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
            self.banner_color_hex = input(prompt)
            
        banner = Banner(
            title=self.banner_title,
            subtitle=self.banner_subtitle,
            description=self.banner_description,
            author=self.banner_author,
            version=self.banner_version,
            style=self.banner_style,
            border_type=self.banner_border,
            width=self.banner_width,
            alignment=self.banner_alignment,
            color=self.banner_color,
            color_hex=self.banner_color_hex
        )

        banner_text = banner.create()
        
        print(banner_text)
        
        prompt = f"{Fore.MAGENTA}Do You Want to Save It [Yes/No]?{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.save_file = input(prompt)
        
        if self.save_file not in ["yes","no","N","Y","Yes","No","y","n"]:
            err("Wrong input")
            return
        
        if self.save_file in ["yes" , "Yes" , "Y" , "y"]:
            prompt = f"{Fore.MAGENTA}path to save file{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
            path = input(prompt)
            path = Path(path)
            
            if path.is_file():
                err("File already exists")
                return
            
            try:
                path.write_text(banner_text, encoding="utf-8")
                print(f"{Fore.YELLOW}[{Fore.RED}+{Fore.YELLOW}] {Fore.GREEN}File saved successfully!")
            except OSError as e:
                err(f"Could not save file: {e}")

    def banner_menu(self):
        print(f"\n{Fore.CYAN}{Style.BRIGHT}╔══════════════════════════════════════════════╗")
        print("║                BANNER GENERATOR              ║")
        print("╠══════════════════════════════════════════════╣")
        print("║                                              ║")
        print(f"║  {Fore.YELLOW}1.{Fore.GREEN} Create Banner                            {Fore.CYAN}║")
        print(f"║  {Fore.YELLOW}2.{Fore.GREEN} Banner Styles Help                       {Fore.CYAN}║")
        print(f"║  {Fore.YELLOW}3.{Fore.GREEN} Border Types Help                        {Fore.CYAN}║")
        print(f"║  {Fore.YELLOW}4.{Fore.GREEN} Text Customization Help                  {Fore.CYAN}║")
        print(f"║  {Fore.YELLOW}5.{Fore.GREEN} Colors Help                              {Fore.CYAN}║")
        print(f"║  {Fore.YELLOW}6.{Fore.GREEN} Banner Examples                          {Fore.CYAN}║")
        print("║                                              ║")
        print(f"║  {Fore.YELLOW}0.{Fore.RED} Back                                     {Fore.CYAN}║")
        print(f"╚══════════════════════════════════════════════╝{Style.RESET_ALL}")

    def banner_styles_help(self):
        print(f"\n{Fore.CYAN}{Style.BRIGHT}  BANNER STYLES HELP{Style.RESET_ALL}")
        print(f"  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")

        print(f"\n  {Fore.MAGENTA}Available Styles:{Style.RESET_ALL}")

        print(f"\n  {Fore.GREEN}1. Classic{Style.RESET_ALL}")
        print("     Traditional banner with a title and centered information.")

        print(f"\n  {Fore.GREEN}2. Simple{Style.RESET_ALL}")
        print("     Minimal design with clean borders and simple text.")

        print(f"\n  {Fore.GREEN}3. Rounded{Style.RESET_ALL}")
        print("     Modern design using rounded corners.")

        print(f"\n  {Fore.GREEN}4. ASCII{Style.RESET_ALL}")
        print("     Banner using basic ASCII characters.")

        print(f"\n  {Fore.GREEN}5. Custom{Style.RESET_ALL}")
        print("     Create a banner with your own configuration.")

        print(f"\n  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")

    def border_types_help(self):
        print(f"\n{Fore.CYAN}{Style.BRIGHT}  BORDER TYPES HELP{Style.RESET_ALL}")
        print(f"  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")

        print(f"\n  {Fore.MAGENTA}Available Border Types:{Style.RESET_ALL}")

        print(f"\n  {Fore.GREEN}1. Single{Style.RESET_ALL}")
        print("     ┌──────────────────────┐")
        print("     │      Your Text       │")
        print("     └──────────────────────┘")

        print(f"\n  {Fore.GREEN}2. Double{Style.RESET_ALL}")
        print("     ╔══════════════════════╗")
        print("     ║      Your Text       ║")
        print("     ╚══════════════════════╝")

        print(f"\n  {Fore.GREEN}3. Rounded{Style.RESET_ALL}")
        print("     ╭──────────────────────╮")
        print("     │      Your Text       │")
        print("     ╰──────────────────────╯")

        print(f"\n  {Fore.GREEN}4. Heavy{Style.RESET_ALL}")
        print("     ┏━━━━━━━━━━━━━━━━━━━━━━┓")
        print("     ┃      Your Text       ┃")
        print("     ┗━━━━━━━━━━━━━━━━━━━━━━┛")

        print(f"\n  {Fore.GREEN}5. ASCII{Style.RESET_ALL}")
        print("     +----------------------+")
        print("     |      Your Text       |")
        print("     +----------------------+")

        print(f"\n  {Fore.GREEN}6. None{Style.RESET_ALL}")
        print("        Your Text")
        print("     No borders are displayed.")

        print(f"\n  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")

    def text_customization_help(self):
        print(f"\n{Fore.CYAN}{Style.BRIGHT}  TEXT CUSTOMIZATION HELP{Style.RESET_ALL}")
        print(f"  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")

        print(f"\n  {Fore.MAGENTA}Available Text Options:{Style.RESET_ALL}")

        print(f"\n  {Fore.GREEN}1. Title{Style.RESET_ALL}")
        print("     The main heading displayed at the top of the banner.")

        print(f"\n  {Fore.GREEN}2. Subtitle{Style.RESET_ALL}")
        print("     Additional text displayed below the title.")

        print(f"\n  {Fore.GREEN}3. Description{Style.RESET_ALL}")
        print("     A short explanation or message inside the banner.")

        print(f"\n  {Fore.GREEN}4. Author{Style.RESET_ALL}")
        print("     Display the developer or author's name.")

        print(f"\n  {Fore.GREEN}5. Version{Style.RESET_ALL}")
        print("     Display the project's version number.")

        print(f"\n  {Fore.GREEN}6. Width{Style.RESET_ALL}")
        print("     Set the total width of the banner.")

        print(f"\n  {Fore.GREEN}7. Alignment{Style.RESET_ALL}")
        print("     Choose how text is positioned inside the banner:")
        print("     - Left")
        print("     - Center")
        print("     - Right")

        print(f"\n  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")
        
    def colors_help(self):
        print(f"\n{Fore.CYAN}{Style.BRIGHT}  COLORS HELP{Style.RESET_ALL}")
        print(f"  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")

        print(f"\n  {Fore.MAGENTA}Available Colors:{Style.RESET_ALL}")

        print(f"\n  {Fore.RED}1. Red{Style.RESET_ALL}")
        print(f"  {Fore.GREEN}2. Green{Style.RESET_ALL}")
        print(f"  {Fore.BLUE}3. Blue{Style.RESET_ALL}")
        print(f"  {Fore.YELLOW}4. Yellow{Style.RESET_ALL}")
        print(f"  {Fore.CYAN}5. Cyan{Style.RESET_ALL}")
        print(f"  {Fore.MAGENTA}6. Magenta{Style.RESET_ALL}")
        print(f"  {Fore.WHITE}7. White{Style.RESET_ALL}")

        print(f"\n  {Fore.MAGENTA}Custom Color:{Style.RESET_ALL}")
        print("     You can also enter a custom HEX color code.")
        print(f"     {Fore.YELLOW}Example: #FF5733{Style.RESET_ALL}")

        print(f"\n  {Fore.MAGENTA}Color Usage:{Style.RESET_ALL}")
        print("     Colors can be used for banner borders and text.")

        print(f"\n  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")

    def start(self):
        termilator_input = CustomInput()
    
        while True:
            try:
                prompt = f"{Fore.MAGENTA}banner{Style.RESET_ALL}{Fore.YELLOW} >>> {Style.RESET_ALL}"
                    
                user_input = termilator_input.get_input(prompt).strip()
            except (EOFError, KeyboardInterrupt):
                print(f"\n{Fore.CYAN}  Returning to Tool...{Style.RESET_ALL}\n")
                return True

            if not user_input:
                continue
            
            parts = shlex.split(user_input)
            command = parts[0].lower()
            
            if command in ["exit" , "quit" , "q" , "0"]:
                print(f"\n{Fore.CYAN}  Returning to Tool...{Style.RESET_ALL}\n")
                return True
            
            if command in ["help" , "?"]:
                self.banner_menu()
                continue
            
            if command == "clear":
                os.system("clear" if os.name == "posix" else "cls")    
                continue
            
            if command == "1":
                self.create_banner()
                
            elif command == "2":
                self.banner_styles_help()

            elif command == "3":
                self.border_types_help()
                
            elif command == "4":
                self.text_customization_help()
                
            elif command == "5":
                self.colors_help()    


class Banner:
    def __init__(
        self,
        title,
        subtitle,
        description,
        author,
        version,
        style,
        border_type,
        width,
        alignment,
        color,
        color_hex=None
    ):
        self.title = title
        self.subtitle = subtitle
        self.description = description
        self.author = author
        self.version = version
        self.style = style
        self.border_type = border_type
        self.width = width
        self.alignment = alignment
        self.color = color
        self.color_hex = color_hex

    def create(self):
        # Border configurations
        borders = {
            "Single":  ("┌", "┐", "└", "┘", "─", "│"),
            "Double":  ("╔", "╗", "╚", "╝", "═", "║"),
            "Rounded": ("╭", "╮", "╰", "╯", "─", "│"),
            "Heavy":   ("┏", "┓", "┗", "┛", "━", "┃"),
            "ASCII":   ("+", "+", "+", "+", "-", "|"),
            "None":    ("", "", "", "", "", "")
        }

        # Color configurations
        colors = {
            "Cyan": Fore.CYAN,
            "Green": Fore.GREEN,
            "Red": Fore.RED,
            "Yellow": Fore.YELLOW,
            "Magenta": Fore.MAGENTA,
            "Blue": Fore.BLUE,
            "White": Fore.WHITE
        }

        # Select border
        tl, tr, bl, br, horizontal, vertical = borders[self.border_type]

        # Select color
        if self.color == "Custom HEX":
            hex_color = self.color_hex.lstrip("#")

            r = int(hex_color[0:2], 16)
            g = int(hex_color[2:4], 16)
            b = int(hex_color[4:6], 16)

            color = f"\033[38;2;{r};{g};{b}m"
        else:
            color = colors[self.color]

        reset = Style.RESET_ALL

        # Calculate inner width
        inner_width = (
            self.width - 2
            if self.border_type != "None"
            else self.width
        )

        # Prepare content
        content = [self.title]

        if self.subtitle:
            content.append(self.subtitle)

        if self.description:
            content.extend(self.description.splitlines())

        if self.author:
            content.append(f"Author: {self.author}")

        if self.version:
            content.append(f"Version: {self.version}")

        # Wrap long lines
        wrapped_content = []

        for line in content:
            if not line:
                wrapped_content.append("")
                continue

            words = line.split()
            current_line = ""

            for word in words:
                if len(word) > inner_width:
                    if current_line:
                        wrapped_content.append(current_line)
                        current_line = ""

                    wrapped_content.extend(
                        word[i:i + inner_width]
                        for i in range(0, len(word), inner_width)
                    )

                elif not current_line:
                    current_line = word

                elif len(current_line) + len(word) + 1 <= inner_width:
                    current_line += " " + word

                else:
                    wrapped_content.append(current_line)
                    current_line = word

            if current_line:
                wrapped_content.append(current_line)

        # Alignment
        def align_text(text):
            if self.alignment == "Center":
                return text.center(inner_width)
            elif self.alignment == "Right":
                return text.rjust(inner_width)
            return text.ljust(inner_width)

        # Generate banner
        lines = []

        if self.style == "Classic":
            lines.append(tl + horizontal * inner_width + tr)

            for line in wrapped_content:
                lines.append(vertical + align_text(line) + vertical)

            lines.append(bl + horizontal * inner_width + br)

        elif self.style == "Simple":
            for line in wrapped_content:
                lines.append(align_text(line))

        elif self.style == "Rounded":
            lines.append("╭" + "─" * inner_width + "╮")

            for line in wrapped_content:
                lines.append("│" + align_text(line) + "│")

            lines.append("╰" + "─" * inner_width + "╯")

        elif self.style == "ASCII":
            lines.append("+" + "-" * inner_width + "+")

            for line in wrapped_content:
                lines.append("|" + align_text(line) + "|")

            lines.append("+" + "-" * inner_width + "+")

        elif self.style == "Custom":
            lines.append(tl + horizontal * inner_width + tr)

            for line in wrapped_content:
                lines.append(vertical + align_text(line) + vertical)

            lines.append(bl + horizontal * inner_width + br)

        return f"{color}{'\n'.join(lines)}{reset}"


class ProgressManager:
    def progress_menu(self):
        print(f"\n{Fore.CYAN}{Style.BRIGHT}╔══════════════════════════════════════════════╗")
        print("║                 PROGRESS BAR                 ║")
        print("╠══════════════════════════════════════════════╣")
        print("║                                              ║")
        print(f"║  {Fore.YELLOW}1.{Fore.GREEN} Create Progress Bar                      {Fore.CYAN}║")
        print(f"║  {Fore.YELLOW}2.{Fore.GREEN} Progress Bar Styles Help                 {Fore.CYAN}║")
        print(f"║  {Fore.YELLOW}3.{Fore.GREEN} Characters Help                          {Fore.CYAN}║")
        print(f"║  {Fore.YELLOW}4.{Fore.GREEN} Colors Help                              {Fore.CYAN}║")
        print(f"║  {Fore.YELLOW}5.{Fore.GREEN} Animation Help                           {Fore.CYAN}║")
        print(f"║  {Fore.YELLOW}6.{Fore.GREEN} Progress Bar Examples                    {Fore.CYAN}║")
        print("║                                              ║")
        print(f"║  {Fore.YELLOW}0.{Fore.RED} Back                                     {Fore.CYAN}║")
        print(f"╚══════════════════════════════════════════════╝{Style.RESET_ALL}")
        
    def create_progress(self):
        prompt = f"{Fore.MAGENTA}total{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.total = int(input(prompt))
        
        prompt = f"{Fore.MAGENTA}width{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.width = int(input(prompt))
        
        prompt = f"{Fore.MAGENTA}label{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.label = input(prompt)
        
        prompt = f"{Fore.MAGENTA}fill char{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.fill_char = input(prompt)
        
        prompt = f"{Fore.MAGENTA}empty char{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.empty_char = input(prompt)
                
        prompt = f"{Fore.MAGENTA}color{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.color = input(prompt)
        
        prompt = f"{Fore.MAGENTA}show percentage{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.show_percentage = input(prompt).strip().lower() in ["yes", "y"]
                
        prompt = f"{Fore.MAGENTA}show counter{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.show_counter = input(prompt).strip().lower() in ["yes", "y"]

        progress = ProgressBar(
            total=self.total,
            width=self.width,
            label=self.label,
            fill_char=self.fill_char,
            empty_char=self.empty_char,
            color=self.color,
            show_percentage=self.show_percentage,
            show_counter=self.show_counter
        )

        for i in range(101):
            progress.update(i)
            time.sleep(0.05)

        progress.finish()
        
    def progress_styles_help(self):
        print(f"\n{Fore.CYAN}{Style.BRIGHT}  PROGRESS BAR STYLES HELP{Style.RESET_ALL}")
        print(f"  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")

        print(f"\n  {Fore.MAGENTA}Available Styles:{Style.RESET_ALL}")

        print(f"\n  {Fore.GREEN}1. Classic{Style.RESET_ALL}")
        print("     [████████████░░░░░░░░] 60%")

        print(f"\n  {Fore.GREEN}2. Blocks{Style.RESET_ALL}")
        print("     ▰▰▰▰▰▰▱▱▱▱ 60%")

        print(f"\n  {Fore.GREEN}3. Minimal{Style.RESET_ALL}")
        print("     [============--------] 60%")

        print(f"\n  {Fore.GREEN}4. Dots{Style.RESET_ALL}")
        print("     ●●●●●●○○○○ 60%")

        print(f"\n  {Fore.GREEN}5. ASCII{Style.RESET_ALL}")
        print("     [######----] 60%")

        print(f"\n  {Fore.GREEN}6. Custom{Style.RESET_ALL}")
        print("     Choose your own characters and appearance.")

        print(f"\n  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")
        
    def progress_characters_help(self):
        print(f"\n{Fore.CYAN}{Style.BRIGHT}  PROGRESS BAR CHARACTERS HELP{Style.RESET_ALL}")
        print(f"  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")

        print(f"\n  {Fore.MAGENTA}Filled Characters:{Style.RESET_ALL}")

        print(f"  {Fore.GREEN}1. Block       █")
        print("  2. Dark Block  ▰")
        print("  3. Hash        #")
        print("  4. Equal       =")
        print("  5. Dot         ●")
        print("  6. Star        *")

        print(f"\n  {Fore.MAGENTA}Empty Characters:{Style.RESET_ALL}")

        print("  1. Light Block ░")
        print("  2. Outline     ▱")
        print("  3. Dash        -")
        print("  4. Dot         ○")
        print("  5. Space       ( )")

        print(f"\n  {Fore.MAGENTA}Example:{Style.RESET_ALL}")
        print("     Filled: █")
        print("     Empty : ░")
        print("     Result: [██████░░░░] 60%")

        print(f"\n  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")
        
    def progress_colors_help(self):
        print(f"\n{Fore.CYAN}{Style.BRIGHT}  PROGRESS BAR COLORS HELP{Style.RESET_ALL}")
        print(f"  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")

        print(f"\n  {Fore.MAGENTA}Available Colors:{Style.RESET_ALL}")

        print(f"\n  {Fore.RED}1. Red")
        print(f"  {Fore.GREEN}2. Green")
        print(f"  {Fore.BLUE}3. Blue")
        print(f"  {Fore.YELLOW}4. Yellow")
        print(f"  {Fore.CYAN}5. Cyan")
        print(f"  {Fore.MAGENTA}6. Magenta")
        print(f"  {Fore.WHITE}7. White")

        print(f"\n  {Fore.MAGENTA}Custom Color:{Style.RESET_ALL}")
        print("     You can also use a custom HEX color.")
        print(f"     {Fore.YELLOW}Example: #FF5733{Style.RESET_ALL}")

        print(f"\n  {Fore.MAGENTA}Color Usage:{Style.RESET_ALL}")
        print("     Change the appearance of the filled progress bar.")
        print("     The empty section can use a different color.")

        print(f"\n  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")
        
    def progress_animation_help(self):
        print(f"\n{Fore.CYAN}{Style.BRIGHT}  PROGRESS BAR ANIMATION HELP{Style.RESET_ALL}")
        print(f"  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")

        print(f"\n  {Fore.MAGENTA}Available Animation Types:{Style.RESET_ALL}")

        print(f"\n  {Fore.GREEN}1. Static{Style.RESET_ALL}")
        print("     Displays a progress bar without animation.")
        print("     [████████░░░░] 60%")

        print(f"\n  {Fore.GREEN}2. Dynamic{Style.RESET_ALL}")
        print("     Updates the progress bar as the task progresses.")

        print(f"\n  {Fore.GREEN}3. Loading Animation{Style.RESET_ALL}")
        print("     Displays an animated loading indicator.")
        print("     [    ]")
        print("     [=   ]")
        print("     [==  ]")
        print("     [=== ]")
        print("     [====]")

        print(f"\n  {Fore.MAGENTA}Animation Speed:{Style.RESET_ALL}")
        print("     Control how quickly the animation updates.")
        print("     Example: 0.1s, 0.5s, 1.0s")

        print(f"\n  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")
        
    def progress_examples(self):
        print(f"\n{Fore.CYAN}{Style.BRIGHT}  PROGRESS BAR EXAMPLES{Style.RESET_ALL}")
        print(f"  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")

        print(f"\n  {Fore.MAGENTA}1. Classic Progress Bar:{Style.RESET_ALL}")
        print("     [████████████░░░░░░░░] 60%")

        print(f"\n  {Fore.MAGENTA}2. Minimal Progress Bar:{Style.RESET_ALL}")
        print("     [============--------] 60%")

        print(f"\n  {Fore.MAGENTA}3. ASCII Progress Bar:{Style.RESET_ALL}")
        print("     [######----] 60%")

        print(f"\n  {Fore.MAGENTA}4. Colored Progress Bar:{Style.RESET_ALL}")
        print(f"     {Fore.GREEN}[████████████░░░░░░░░] 60%{Style.RESET_ALL}")

        print(f"\n  {Fore.MAGENTA}5. Progress With Label:{Style.RESET_ALL}")
        print("     Downloading Files...")
        print("     [████████████░░░░░░░░] 60%")

        print(f"\n  {Fore.MAGENTA}6. Progress With Counter:{Style.RESET_ALL}")
        print("     [████████████░░░░░░░░] 60%")
        print("     Progress: 60/100")

        print(f"\n  {Fore.MAGENTA}7. Completed Progress:{Style.RESET_ALL}")
        print(f"     {Fore.GREEN}[████████████████████] 100%{Style.RESET_ALL}")

        print(f"\n  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")

    def start(self):
        termilator_input = CustomInput()
    
        while True:
            try:
                prompt = f"{Fore.MAGENTA}progress{Style.RESET_ALL}{Fore.YELLOW} >>> {Style.RESET_ALL}"
                    
                user_input = termilator_input.get_input(prompt).strip()
            except (EOFError, KeyboardInterrupt):
                print(f"\n{Fore.CYAN}  Returning to Tool...{Style.RESET_ALL}\n")
                return True

            if not user_input:
                continue
            
            parts = shlex.split(user_input)
            command = parts[0].lower()
            
            if command in ["exit" , "quit" , "q" , "0"]:
                print(f"\n{Fore.CYAN}  Returning to Tool...{Style.RESET_ALL}\n")
                return True
            
            if command in ["help" , "?"]:
                self.progress_menu()
                continue
            
            if command == "clear":
                os.system("clear" if os.name == "posix" else "cls")    
                continue
            
            if command == "1":
                self.create_progress()
                
            elif command == "2":
                self.progress_styles_help()

            elif command == "3":
                self.progress_characters_help()
                
            elif command == "4":
                self.progress_colors_help()
                
            elif command == "5":
                self.progress_animation_help()    
            
            elif command == "6":
                self.progress_examples()


class ProgressBar:
    def __init__(
        self,
        total,
        width,
        label,
        fill_char,
        empty_char,
        color,
        show_percentage,
        show_counter
    ):
        self.total = total
        self.width = width
        self.label = label
        self.fill_char = fill_char
        self.empty_char = empty_char
        self.color = color
        self.show_percentage = show_percentage
        self.show_counter = show_counter
        self.current = 0

        self.colors = {
            "Red": Fore.RED,
            "Green": Fore.GREEN,
            "Blue": Fore.BLUE,
            "Yellow": Fore.YELLOW,
            "Cyan": Fore.CYAN,
            "Magenta": Fore.MAGENTA,
            "White": Fore.WHITE
        }

        self.started = False

    def create(self, current=0):
        self.current = current

        percentage = (current / self.total) * 100

        filled = int((current / self.total) * self.width)
        empty = self.width - filled

        bar = self.fill_char * filled + self.empty_char * empty

        color = self.colors[self.color]

        progress_line = f"[{color}{bar}{Style.RESET_ALL}]"

        if self.show_percentage:
            progress_line += f" {percentage:.1f}%"

        if self.show_counter:
            progress_line += f" ({current}/{self.total})"

        lines = []

        if self.label:
            lines.append(self.label)

        lines.append(progress_line)

        return "\n".join(lines)

    def update(self, current):
        output = self.create(current)
        lines = output.splitlines()

        if not self.started:
            sys.stdout.write(output)
            self.started = True
        else:
            sys.stdout.write("\r\033[2K")
            sys.stdout.write(lines[-1])

        sys.stdout.flush()

    def finish(self):
        self.update(self.total)
        print()


class SpinnerManager:
    def __init__(self):
               
        self.styles = {
            1: ["|", "/", "-", "\\"],

            2: [".", "..", "..."],

            3: [
                "⠋", "⠙", "⠹", "⠸", "⠼",
                "⠴", "⠦", "⠧", "⠇", "⠏"
            ],

            4: ["◐", "◓", "◑", "◒"],

            5: ["▖", "▘", "▝", "▗"],

            6: [
                "←", "↖", "↑", "↗",
                "→", "↘", "↓", "↙"
            ],

            7: []
        }
       
        self.colors = {
            1 : Fore.RED,
            2 : Fore.GREEN,
            3 : Fore.BLUE,
            4 : Fore.YELLOW,
            5 : Fore.MAGENTA,
            6 : Fore.CYAN,
            7 : Fore.WHITE,
            8 : Style.RESET_ALL,
        }
        
        self.speeds = {
            1: 0.50,  # Very Slow
            2: 0.30,  # Slow
            3: 0.10,  # Normal
            4: 0.05,  # Fast
            5: 0.02,  # Very Fast
            6: "Custom"
        }    
        
    def spinner_menu(self):
        print(f"""
    {Fore.CYAN}╔══════════════════════════════════════════════╗
    ║{Fore.YELLOW}                    SPINNER                   {Fore.CYAN}║
    ╠══════════════════════════════════════════════╣
    ║                                              ║
    ║  {Fore.GREEN}1.{Style.RESET_ALL} Create Spinner                           {Fore.CYAN}║
    ║  {Fore.GREEN}2.{Style.RESET_ALL} Spinner Styles Help                      {Fore.CYAN}║
    ║  {Fore.GREEN}3.{Style.RESET_ALL} Colors Help                              {Fore.CYAN}║
    ║  {Fore.GREEN}4.{Style.RESET_ALL} Animation Speed Help                     {Fore.CYAN}║
    ║  {Fore.GREEN}5.{Style.RESET_ALL} Spinner Examples                         {Fore.CYAN}║
    ║                                              ║
    ║  {Fore.RED}0.{Style.RESET_ALL} Back                                     {Fore.CYAN}║
    ╚══════════════════════════════════════════════╝{Style.RESET_ALL}
    """)

    def spinner_styles_help(self):
        print(f"""
    {Fore.CYAN}╔══════════════════════════════════════════════════════╗
    ║                  SPINNER STYLES HELP                 ║
    ╠══════════════════════════════════════════════════════╣
    ║                                                      ║
    ║  {Fore.YELLOW}1. Classic{Fore.CYAN}                                          ║
    ║     Frames: {Fore.GREEN}| / - \\{Fore.CYAN}                                  ║
    ║     A simple and familiar rotating line animation.   ║
    ║                                                      ║
    ║  {Fore.YELLOW}2. Dots{Fore.CYAN}                                             ║
    ║     Frames: {Fore.GREEN}. .. ...{Fore.CYAN}                                 ║
    ║     Animated dots that appear one after another.     ║
    ║                                                      ║
    ║  {Fore.YELLOW}3. Braille{Fore.CYAN}                                          ║
    ║     Frames: {Fore.GREEN}⠋ ⠙ ⠹ ⠸ ⠼ ⠴ ⠦ ⠧ ⠇ ⠏{Fore.CYAN}                      ║
    ║     Smooth rotating animation using Braille symbols. ║
    ║                                                      ║
    ║  {Fore.YELLOW}4. Circle{Fore.CYAN}                                           ║
    ║     Frames: {Fore.GREEN}◐ ◓ ◑ ◒{Fore.CYAN}                                  ║
    ║     A rotating circle animation.                     ║
    ║                                                      ║
    ║  {Fore.YELLOW}5. Blocks{Fore.CYAN}                                           ║
    ║     Frames: {Fore.GREEN}▖ ▘ ▝ ▗{Fore.CYAN}                                  ║
    ║     A geometric animation using block characters.    ║
    ║                                                      ║
    ║  {Fore.YELLOW}6. Arrows{Fore.CYAN}                                           ║
    ║     Frames: {Fore.GREEN}← ↖ ↑ ↗ → ↘ ↓ ↙{Fore.CYAN}                          ║
    ║     A rotating arrow animation.                      ║
    ║                                                      ║
    ║  {Fore.YELLOW}7. Custom{Fore.CYAN}                                           ║
    ║     Frames: User-defined characters.                 ║
    ║     Create your own spinner animation.               ║
    ║                                                      ║
    ║  {Fore.RED}0. Back{Fore.CYAN}                                             ║
    ╚══════════════════════════════════════════════════════╝
    {Style.RESET_ALL}""")

    def spinner_colors_help(self):
        print(f"""
    {Fore.CYAN}╔══════════════════════════════════════════════════════╗
    ║                   SPINNER COLORS HELP                ║
    ╠══════════════════════════════════════════════════════╣
    ║                                                      ║
    ║  {Fore.RED}1. Red{Fore.CYAN}                                              ║
    ║     Color: {Fore.RED}● Red{Fore.CYAN}                                     ║
    ║                                                      ║
    ║  {Fore.GREEN}2. Green{Fore.CYAN}                                            ║
    ║     Color: {Fore.GREEN}● Green{Fore.CYAN}                                   ║
    ║                                                      ║
    ║  {Fore.BLUE}3. Blue{Fore.CYAN}                                             ║
    ║     Color: {Fore.BLUE}● Blue{Fore.CYAN}                                    ║
    ║                                                      ║
    ║  {Fore.YELLOW}4. Yellow{Fore.CYAN}                                           ║
    ║     Color: {Fore.YELLOW}● Yellow{Fore.CYAN}                                  ║
    ║                                                      ║
    ║  {Fore.MAGENTA}5. Magenta{Fore.CYAN}                                          ║
    ║     Color: {Fore.MAGENTA}● Magenta{Fore.CYAN}                                 ║
    ║                                                      ║
    ║  {Fore.CYAN}6. Cyan{Fore.CYAN}                                             ║
    ║     Color: {Fore.CYAN}● Cyan{Fore.CYAN}                                    ║
    ║                                                      ║
    ║  {Fore.WHITE}7. White{Fore.CYAN}                                            ║
    ║     Color: {Fore.WHITE}● White{Fore.CYAN}                                   ║
    ║                                                      ║
    ║  {Fore.YELLOW}8. Custom HEX{Fore.CYAN}                                       ║
    ║     Enter a custom HEX color (e.g. #FF5733).         ║
    ║                                                      ║
    ║  {Fore.RED}0. Back{Fore.CYAN}                                             ║
    ╚══════════════════════════════════════════════════════╝
    {Style.RESET_ALL}""")

    def spinner_speed_help(self):
        print(f"""
    {Fore.CYAN}╔══════════════════════════════════════════════════════╗
    ║               SPINNER ANIMATION SPEED HELP           ║
    ╠══════════════════════════════════════════════════════╣
    ║                                                      ║
    ║  {Fore.YELLOW}1. Very Slow{Fore.CYAN}                                        ║
    ║     Interval: {Fore.GREEN}0.50 seconds{Fore.CYAN}                           ║
    ║     A slow and relaxed animation.                    ║
    ║                                                      ║
    ║  {Fore.YELLOW}2. Slow{Fore.CYAN}                                             ║
    ║     Interval: {Fore.GREEN}0.30 seconds{Fore.CYAN}                           ║
    ║     A gentle animation speed.                        ║
    ║                                                      ║
    ║  {Fore.YELLOW}3. Normal{Fore.CYAN}                                           ║
    ║     Interval: {Fore.GREEN}0.10 seconds{Fore.CYAN}                           ║
    ║     A balanced and smooth animation.                 ║
    ║                                                      ║
    ║  {Fore.YELLOW}4. Fast{Fore.CYAN}                                             ║
    ║     Interval: {Fore.GREEN}0.05 seconds{Fore.CYAN}                           ║
    ║     A quick and responsive animation.                ║
    ║                                                      ║
    ║  {Fore.YELLOW}5. Very Fast{Fore.CYAN}                                        ║
    ║     Interval: {Fore.GREEN}0.02 seconds{Fore.CYAN}                           ║
    ║     A very rapid animation.                          ║
    ║                                                      ║
    ║  {Fore.YELLOW}6. Custom{Fore.CYAN}                                           ║
    ║     Enter your own interval in seconds.              ║
    ║     Example: {Fore.GREEN}0.15{Fore.CYAN}                                    ║
    ║                                                      ║
    ║  {Fore.RED}0. Back{Fore.CYAN}                                             ║
    ╚══════════════════════════════════════════════════════╝
    {Style.RESET_ALL}""")

    def spinner_examples(self):
        print(f"""
    {Fore.CYAN}╔══════════════════════════════════════════════════════╗
    ║                   SPINNER EXAMPLES                   ║
    ╠══════════════════════════════════════════════════════╣
    ║                                                      ║
    ║  {Fore.YELLOW}1. Classic Spinner{Fore.CYAN}                                  ║
    ║     Style: {Fore.GREEN}Classic{Fore.CYAN}                                   ║
    ║     Color: {Fore.GREEN}Green{Fore.CYAN}                                     ║
    ║     Speed: {Fore.GREEN}0.10 seconds{Fore.CYAN}                              ║
    ║     Example: {Fore.GREEN}| Loading...{Fore.CYAN}                            ║
    ║                                                      ║
    ║  {Fore.YELLOW}2. Dots Spinner{Fore.CYAN}                                     ║
    ║     Style: {Fore.GREEN}Dots{Fore.CYAN}                                      ║
    ║     Color: {Fore.CYAN}Cyan{Fore.CYAN}                                      ║
    ║     Speed: {Fore.GREEN}0.20 seconds{Fore.CYAN}                              ║
    ║     Example: {Fore.GREEN}... Connecting to server{Fore.CYAN}                ║
    ║                                                      ║
    ║  {Fore.YELLOW}3. Braille Spinner{Fore.CYAN}                                  ║
    ║     Style: {Fore.GREEN}Braille{Fore.CYAN}                                   ║
    ║     Color: {Fore.MAGENTA}Magenta{Fore.CYAN}                                   ║
    ║     Speed: {Fore.GREEN}0.05 seconds{Fore.CYAN}                              ║
    ║     Example: {Fore.GREEN}⠋ Processing data...{Fore.CYAN}                    ║
    ║                                                      ║
    ║  {Fore.YELLOW}4. Circle Spinner{Fore.CYAN}                                   ║
    ║     Style: {Fore.GREEN}Circle{Fore.CYAN}                                    ║
    ║     Color: {Fore.BLUE}Blue{Fore.CYAN}                                      ║
    ║     Speed: {Fore.GREEN}0.10 seconds{Fore.CYAN}                              ║
    ║     Example: {Fore.GREEN}◐ Installing packages...{Fore.CYAN}                ║
    ║                                                      ║
    ║  {Fore.YELLOW}5. Blocks Spinner{Fore.CYAN}                                   ║
    ║     Style: {Fore.GREEN}Blocks{Fore.CYAN}                                    ║
    ║     Color: {Fore.YELLOW}Yellow{Fore.CYAN}                                    ║
    ║     Speed: {Fore.GREEN}0.15 seconds{Fore.CYAN}                              ║
    ║     Example: {Fore.GREEN}▖ Downloading files...{Fore.CYAN}                  ║
    ║                                                      ║
    ║  {Fore.YELLOW}6. Arrows Spinner{Fore.CYAN}                                   ║
    ║     Style: {Fore.GREEN}Arrows{Fore.CYAN}                                    ║
    ║     Color: {Fore.RED}Red{Fore.CYAN}                                       ║
    ║     Speed: {Fore.GREEN}0.08 seconds{Fore.CYAN}                              ║
    ║     Example: {Fore.GREEN}↗ Updating system...{Fore.CYAN}                    ║
    ║                                                      ║
    ║  {Fore.YELLOW}7. Custom Spinner{Fore.CYAN}                                   ║
    ║     Style: {Fore.GREEN}Custom{Fore.CYAN}                                    ║
    ║     Color: {Fore.GREEN}Custom HEX{Fore.CYAN}                                ║
    ║     Speed: {Fore.GREEN}0.12 seconds{Fore.CYAN}                              ║
    ║     Example: {Fore.GREEN}★ ☆ Updating application...{Fore.CYAN}             ║
    ║                                                      ║
    ║  {Fore.RED}0. Back{Fore.CYAN}                                             ║
    ╚══════════════════════════════════════════════════════╝
    {Style.RESET_ALL}""")
        
    def create(self):

        self.get_style()
            
        self.get_color()
        
        self.get_speed()
        
        spinner = Spinner(
            self.frames,
            self.color,
            self.speed
        )
        
        prompt = f"{Fore.MAGENTA}Massage{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.message = input(prompt)
        
        spinner.show(message=self.message)

    def get_style(self):
        self.spinner_styles_help()
        prompt = f"{Fore.MAGENTA}Styles [1 to 7]{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        try:
            self.style = int(input(prompt))       

        except ValueError:
            err("Wrong input")
            warn("You must enter a number from 1 to 7")
            return            

        if not self.style in range(1,8):
            err("Wrong input")
            warn("You should enter number from 1 to 7")
            return

        if self.style == 7:
            prompt = f"{Fore.MAGENTA}Enter frames number{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
            frame = input(prompt)
            
            try:
                frame = int(frame)

            except:
                err("Wrong input")
                warn("you must enter a number")
                return

            self.frames = []
            for _ in range(frame):
                prompt = f"{Fore.MAGENTA}frame{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
                frame = input(prompt)
                
                self.frames.append(frame)

        else:
            self.frames = self.styles[self.style]
        
        ok("Frames saved sucessfully")        
        for frame in self.frames:
            info(frame)
    
    def get_color(self):
        self.spinner_colors_help()

        prompt = (
            f"{Fore.MAGENTA}Colors [1 to 8]"
            f"{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        )

        try:
            self.color_id = int(input(prompt))

        except ValueError:
            err("Wrong input")
            warn("You must enter a number from 1 to 8")
            return

        if self.color_id not in range(1, 9):
            err("Wrong input")
            warn("You must enter a number from 1 to 8")
            return

        # Custom HEX color
        if self.color_id == 8:
            prompt = (
                f"{Fore.MAGENTA}Custom HEX Color"
                f"{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
            )

            self.color_hex = input(prompt).strip()

            if not self.is_valid_hex(self.color_hex):
                err("Wrong HEX")
                warn("Please enter a valid HEX color (e.g. #FF5733)")
                return

            self.color = self.hex_to_ansi(self.color_hex)

        # Predefined colors
        else:
            self.color = self.colors[self.color_id]

        print(f"\n{self.color}Selected Color{Style.RESET_ALL}")

    def get_speed(self):
        self.spinner_speed_help()
        prompt = f"{Fore.MAGENTA}Speed [1 to 6]{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"

        try:
            self.speed_id = int(input(prompt))
            
        except ValueError:
            err("Wrong input")
            warn("You must enter a number from 1 to 6")
            return

        if self.speed_id not in range(1, 7):
            err("Wrong input")
            warn("You must enter a number from 1 to 6")
            return

        if self.speed_id == 6:
            prompt = f"{Fore.MAGENTA}Speed (interval is in seconds){Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
            try:
                self.speed = float(input(prompt))
                
            except ValueError:
                err("Wrong input")
                warn("You must enter a number")
                return
            
        else:
            self.speed = self.speeds[self.speed_id]
            
        ok(f"Selected speed : {self.speed}")
            

    def is_valid_hex(self, hex_color):
        return bool(re.fullmatch(r"#?[0-9A-Fa-f]{6}", hex_color))

    def hex_to_ansi(self, hex_color):
        hex_color = hex_color.lstrip("#")

        r = int(hex_color[0:2], 16)
        g = int(hex_color[2:4], 16)
        b = int(hex_color[4:6], 16)

        return f"\033[38;2;{r};{g};{b}m" 

    def start(self):
        termilator_input = CustomInput()
    
        while True:
            try:
                prompt = f"{Fore.MAGENTA}spinner{Style.RESET_ALL}{Fore.YELLOW} >>> {Style.RESET_ALL}"
                    
                user_input = termilator_input.get_input(prompt).strip()
            except (EOFError, KeyboardInterrupt):
                print(f"\n{Fore.CYAN}  Returning to Tool...{Style.RESET_ALL}\n")
                return True

            if not user_input:
                continue
            
            parts = shlex.split(user_input)
            command = parts[0].lower()
            
            if command in ["exit" , "quit" , "q" , "0"]:
                print(f"\n{Fore.CYAN}  Returning to Tool...{Style.RESET_ALL}\n")
                return True
            
            if command in ["help" , "?"]:
                self.spinner_menu()
                continue
            
            if command == "clear":
                os.system("clear" if os.name == "posix" else "cls")    
                continue
            
            if command == "1":
                self.create()
                
            elif command == "2":
                self.spinner_styles_help()

            elif command == "3":
                self.spinner_colors_help()
                
            elif command == "4":
                self.spinner_speed_help()
                
            elif command == "5":
                self.spinner_examples()    



class Spinner:
    def __init__(
        self,
        frames,
        color,
        speed
    ):
        self.frames = frames
        
        self.color = color
        
        self.speed = speed
        

    def show(self, message="Loading..."):
        warn("Press Ctrl + C to break")

        index = 0

        try:
            while True:
                frame = self.frames[index]

                sys.stdout.write(
                    f"\r{self.color}{frame}{Style.RESET_ALL} {message}"
                )
                sys.stdout.flush()

                time.sleep(self.speed)

                index = (index + 1) % len(self.frames)

        except KeyboardInterrupt:
            sys.stdout.write("\r\033[2K")
            sys.stdout.flush()


class ClipBoard:
    def copy(self):
        prompt = f"{Fore.MAGENTA}Text{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        text = input(prompt)

        pyperclip.copy(text)
        ok("Text was succsesfully saved")

    def read_clipboard(self):
        text = pyperclip.paste()

        if not text:
            warn("Clipboard is empty")
            return

        print(f"\n{Fore.GREEN}Clipboard Content:{Style.RESET_ALL}")
        info(text)

    def clear_clipboard(self):
        pyperclip.copy("")

        print(f"{Fore.GREEN}Clipboard cleared successfully!{Style.RESET_ALL}")

    def save_clipboard(self):
        text = pyperclip.paste()

        if not text:
            warn("Clipboard is empty")
            return

        prompt = f"{Fore.MAGENTA}File Path{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        path = input(prompt)
        path = Path(path)
            
        if path.is_file():
            err("File already exists")
            return
            
        try:
            path.write_text(text, encoding="utf-8")
            print(f"{Fore.YELLOW}[{Fore.RED}+{Fore.YELLOW}] {Fore.GREEN}File saved successfully!")

        except OSError as e:
            err(f"Could not save file: {e}")

    def copy_file_to_clipboard(self):
        prompt = f"{Fore.MAGENTA}File Path{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        path = input(prompt)

        if not path:
            err("File Path cannot be empty")
            return

        path_object = Path(path)

        if not path_object.is_file():
            err("File does not exist")
            return
        
        try:
            with open(path, "r", encoding="utf-8") as file:
                text = file.read()

            if not text:
                warn("File is empty")
                return

            pyperclip.copy(text)

            print(
                f"{Fore.GREEN}File contents copied to clipboard successfully!"
                f"{Style.RESET_ALL}"
            )

        except FileNotFoundError:
            err("File not found")

        except PermissionError:
            err("Permission denied")

        except OSError as error:
            err(f"Could not read file: {error}")


    def clipboard_menu(self):
        print(f"""
    {Fore.CYAN}╔══════════════════════════════════════════════╗
    ║{Fore.YELLOW}                  CLIPBOARD                   {Fore.CYAN}║
    ╠══════════════════════════════════════════════╣
    ║                                              ║
    ║  {Fore.GREEN}1.{Style.RESET_ALL} Copy to Clipboard                        {Fore.CYAN}║
    ║  {Fore.GREEN}2.{Style.RESET_ALL} Read Clipboard                           {Fore.CYAN}║
    ║  {Fore.GREEN}3.{Style.RESET_ALL} Clear Clipboard                          {Fore.CYAN}║
    ║  {Fore.GREEN}4.{Style.RESET_ALL} Save Clipboard to File                   {Fore.CYAN}║
    ║  {Fore.GREEN}5.{Style.RESET_ALL} Copy File to Clipboard                   {Fore.CYAN}║
    ║                                              ║
    ║  {Fore.RED}0.{Style.RESET_ALL} Back                                     {Fore.CYAN}║
    ╚══════════════════════════════════════════════╝
    {Style.RESET_ALL}""")    

    def start(self):
        termilator_input = CustomInput()
    
        while True:
            try:
                prompt = f"{Fore.MAGENTA}clipboard{Style.RESET_ALL}{Fore.YELLOW} >>> {Style.RESET_ALL}"
                    
                user_input = termilator_input.get_input(prompt).strip()
            except (EOFError, KeyboardInterrupt):
                print(f"\n{Fore.CYAN}  Returning to Tool...{Style.RESET_ALL}\n")
                return True

            if not user_input:
                continue
            
            parts = shlex.split(user_input)
            command = parts[0].lower()
            
            if command in ["exit" , "quit" , "q" , "0"]:
                print(f"\n{Fore.CYAN}  Returning to Tool...{Style.RESET_ALL}\n")
                return True
            
            if command in ["help" , "?"]:
                self.clipboard_menu()
                continue
            
            if command == "clear":
                os.system("clear" if os.name == "posix" else "cls")    
                continue
            
            if command == "1":
                self.copy()
                
            elif command == "2":
                self.read_clipboard()

            elif command == "3":
                self.clear_clipboard()
                
            elif command == "4":
                self.save_clipboard()
                
            elif command == "5":
                self.copy_file_to_clipboard()    



class Notify:
    def __init__(self):
        self.notification_types = {
            1: {
                "icon": "dialog-information",
                "urgency": "normal"
            },
            2: {
                "icon": "emblem-default",
                "urgency": "normal"
            },
            3: {
                "icon": "dialog-warning",
                "urgency": "normal"
            },
            4: {
                "icon": "dialog-error",
                "urgency": "critical"
            }
        }

    def notification_types_help(self):
        print(f"""
    {Fore.CYAN}╔══════════════════════════════════════════════════════╗
    ║              NOTIFICATION TYPES HELP                 ║
    ╠══════════════════════════════════════════════════════╣
    ║                                                      ║
    ║  {Fore.YELLOW}1. Info{Fore.CYAN}                                             ║
    ║     General information or status updates.           ║
    ║     Example: Application started successfully.       ║
    ║                                                      ║
    ║  {Fore.GREEN}2. Success{Fore.CYAN}                                          ║
    ║     Indicates that an operation completed correctly. ║
    ║     Example: File downloaded successfully.           ║
    ║                                                      ║
    ║  {Fore.YELLOW}3. Warning{Fore.CYAN}                                          ║
    ║     Alerts the user about a potential issue.         ║
    ║     Example: Disk space is running low.              ║
    ║                                                      ║
    ║  {Fore.RED}4. Error{Fore.CYAN}                                            ║
    ║     Indicates that an operation has failed.          ║
    ║     Example: Connection to server failed.            ║
    ║                                                      ║
    ║  {Fore.MAGENTA}5. Custom{Fore.CYAN}                                           ║
    ║     Create a notification with your own title        ║
    ║     and message.                                     ║
    ║                                                      ║
    ║  {Fore.RED}0. Back{Fore.CYAN}                                             ║
    ╚══════════════════════════════════════════════════════╝
    {Style.RESET_ALL}""")

    def notification_icons_help(self):
        print(f"""
    {Fore.CYAN}╔══════════════════════════════════════════════════════╗
    ║                  NOTIFICATION ICONS HELP             ║
    ╠══════════════════════════════════════════════════════╣
    ║                                                      ║
    ║  {Fore.YELLOW}1. Info{Fore.CYAN}                                             ║
    ║     Icon: {Fore.BLUE}dialog-information{Fore.CYAN}                         ║
    ║     Used for general information.                    ║
    ║                                                      ║
    ║  {Fore.GREEN}2. Success{Fore.CYAN}                                          ║
    ║     Icon: {Fore.GREEN}emblem-default{Fore.CYAN}                             ║
    ║     Used for successful operations.                  ║
    ║                                                      ║
    ║  {Fore.YELLOW}3. Warning{Fore.CYAN}                                          ║
    ║     Icon: {Fore.YELLOW}dialog-warning{Fore.CYAN}                             ║
    ║     Used for warnings and potential problems.        ║
    ║                                                      ║
    ║  {Fore.RED}4. Error{Fore.CYAN}                                            ║
    ║     Icon: {Fore.RED}dialog-error{Fore.CYAN}                               ║
    ║     Used when an operation fails.                    ║
    ║                                                      ║
    ║  {Fore.MAGENTA}5. Custom{Fore.CYAN}                                           ║
    ║     Icon: Choose an installed system icon name       ║
    ║     or provide a custom icon path.                   ║
    ║                                                      ║
    ║  {Fore.RED}0. Back{Fore.CYAN}                                             ║
    ╚══════════════════════════════════════════════════════╝
    {Style.RESET_ALL}""")

    def notification_duration_help(self):
        print(f"""
    {Fore.CYAN}╔══════════════════════════════════════════════════════╗
    ║               NOTIFICATION DURATION HELP             ║
    ╠══════════════════════════════════════════════════════╣
    ║                                                      ║
    ║  {Fore.YELLOW}1. Short{Fore.CYAN}                                            ║
    ║     Duration: {Fore.GREEN}2000 ms (2 seconds){Fore.CYAN}                    ║
    ║     A brief notification.                            ║
    ║                                                      ║
    ║  {Fore.YELLOW}2. Normal{Fore.CYAN}                                           ║
    ║     Duration: {Fore.GREEN}5000 ms (5 seconds){Fore.CYAN}                    ║
    ║     Standard notification duration.                  ║
    ║                                                      ║
    ║  {Fore.YELLOW}3. Long{Fore.CYAN}                                             ║
    ║     Duration: {Fore.GREEN}10000 ms (10 seconds){Fore.CYAN}                  ║
    ║     Keeps the notification visible longer.           ║
    ║                                                      ║
    ║  {Fore.YELLOW}4. Custom{Fore.CYAN}                                           ║
    ║     Enter your own duration in milliseconds.         ║
    ║     Example: {Fore.GREEN}7000{Fore.CYAN}                                    ║
    ║                                                      ║
    ║  {Fore.RED}0. Back{Fore.CYAN}                                             ║
    ╚══════════════════════════════════════════════════════╝
{Style.RESET_ALL}""")
        
    def notification_urgency_help(self):
        print(f"""
    {Fore.CYAN}╔══════════════════════════════════════════════╗
    ║{Fore.YELLOW}                URGENCY LEVELS                {Fore.CYAN}║
    ╠══════════════════════════════════════════════╣
    ║                                              ║
    ║  {Fore.GREEN}1. Low{Style.RESET_ALL}                                      {Fore.CYAN}║
    ║     {Fore.WHITE}For unimportant notifications.{Style.RESET_ALL}           {Fore.CYAN}║
    ║     {Fore.WHITE}Example: Background task completed.{Style.RESET_ALL}      {Fore.CYAN}║
    ║                                              ║
    ║  {Fore.GREEN}2. Normal{Style.RESET_ALL}                                   {Fore.CYAN}║
    ║     {Fore.WHITE}For regular notifications.{Style.RESET_ALL}               {Fore.CYAN}║
    ║     {Fore.WHITE}Example: Download completed.{Style.RESET_ALL}             {Fore.CYAN}║
    ║                                              ║
    ║  {Fore.GREEN}3. Critical{Style.RESET_ALL}                                {Fore.CYAN}║
    ║     {Fore.WHITE}For urgent notifications that need attention.{Style.RESET_ALL} ║
    ║     {Fore.WHITE}Example: System error or connection failure.{Style.RESET_ALL} {Fore.CYAN}║
    ║                                              ║
    ╠══════════════════════════════════════════════╣
    ║                 {Fore.YELLOW}USAGE EXAMPLES{Fore.CYAN}                 ║
    ╠══════════════════════════════════════════════╣
    ║                                              ║
    ║  {Fore.GREEN}Low:{Style.RESET_ALL}      --urgency low                    {Fore.CYAN}║
    ║  {Fore.GREEN}Normal:{Style.RESET_ALL}   --urgency normal                 {Fore.CYAN}║
    ║  {Fore.GREEN}Critical:{Style.RESET_ALL} --urgency critical               {Fore.CYAN}║
    ║                                              ║
    ╚══════════════════════════════════════════════╝
    {Style.RESET_ALL}""")

    def notification_examples(self):
        print(f"""
    {Fore.CYAN}╔══════════════════════════════════════════════════════╗
    ║                 NOTIFICATION EXAMPLES                ║
    ╠══════════════════════════════════════════════════════╣
    ║                                                      ║
    ║  {Fore.YELLOW}1. Information Notification{Fore.CYAN}                         ║
    ║     Title: {Fore.GREEN}Terminal Toolkit{Fore.CYAN}                          ║
    ║     Message: Application is running.                 ║
    ║     Type: {Fore.BLUE}Info{Fore.CYAN}                                       ║
    ║                                                      ║
    ║  {Fore.YELLOW}2. Success Notification{Fore.CYAN}                             ║
    ║     Title: {Fore.GREEN}Download Complete{Fore.CYAN}                         ║
    ║     Message: Your file was downloaded successfully.  ║
    ║     Type: {Fore.GREEN}Success{Fore.CYAN}                                    ║
    ║                                                      ║
    ║  {Fore.YELLOW}3. Warning Notification{Fore.CYAN}                             ║
    ║     Title: {Fore.GREEN}Low Disk Space{Fore.CYAN}                            ║
    ║     Message: Your disk is almost full.               ║
    ║     Type: {Fore.YELLOW}Warning{Fore.CYAN}                                    ║
    ║                                                      ║
    ║  {Fore.YELLOW}4. Error Notification{Fore.CYAN}                               ║
    ║     Title: {Fore.GREEN}Connection Failed{Fore.CYAN}                         ║
    ║     Message: Unable to connect to the server.        ║
    ║     Type: {Fore.RED}Error{Fore.CYAN}                                      ║
    ║                                                      ║
    ║  {Fore.YELLOW}5. Custom Notification{Fore.CYAN}                              ║
    ║     Title: {Fore.GREEN}My Notification{Fore.CYAN}                           ║
    ║     Message: This is a custom notification.          ║
    ║     Type: {Fore.MAGENTA}Custom{Fore.CYAN}                                     ║
    ║                                                      ║
    ║  {Fore.RED}0. Back{Fore.CYAN}                                             ║
    ╚══════════════════════════════════════════════════════╝
    {Style.RESET_ALL}""")

    def notify_menu(self):
        print(f"""
    {Fore.CYAN}╔══════════════════════════════════════════════╗
    ║{Fore.YELLOW}                    NOTIFY                    {Fore.CYAN}║
    ╠══════════════════════════════════════════════╣
    ║                                              ║
    ║  {Fore.GREEN}1.{Style.RESET_ALL} Send Notification                        {Fore.CYAN}║
    ║  {Fore.GREEN}2.{Style.RESET_ALL} Notification Types Help                  {Fore.CYAN}║
    ║  {Fore.GREEN}3.{Style.RESET_ALL} Icons Help                               {Fore.CYAN}║
    ║  {Fore.GREEN}4.{Style.RESET_ALL} Duration Help                            {Fore.CYAN}║
    ║  {Fore.GREEN}5.{Style.RESET_ALL} Urgency Help                            {Fore.CYAN}║
    ║  {Fore.GREEN}6.{Style.RESET_ALL} Notification Examples                    {Fore.CYAN}║
    ║                                              ║
    ║  {Fore.RED}0.{Style.RESET_ALL} Back                                     {Fore.CYAN}║
    ╚══════════════════════════════════════════════╝
    {Style.RESET_ALL}""")
        
    def notification_input(self):
        prompt = f"{Fore.MAGENTA}Notification Title{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.title = input(prompt)
        
        prompt = f"{Fore.MAGENTA}Notification Massage{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        self.massage = input(prompt)
        
        self.notification_types_help()
        prompt = f"{Fore.MAGENTA}Notification Type{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
        
        try:
            self.type = int(input(prompt))     

        except ValueError:
            err("Input must be a number from 1 to 5")
            return
        
        if not self.type in range(1,6):
            err("Input must be a number from 1 to 5")
            return
        
        if self.type == 5:
            self.notification_icons_help()
            prompt = f"{Fore.MAGENTA}Notification Icon{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
            
            try:
                self.icon = int(input(prompt))
                
            except ValueError:
                err("Input must be a number from 1 to 5")
                return

            if not self.icon in range(1,6):
                err("Input must be a number from 1 to 5")
                return
        
            if self.icon == 5:
                prompt = f"{Fore.MAGENTA}Icon Path{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
                self.icon_path = input(prompt)
                
                self.icon_path = Path(self.icon_path)
                
                if not self.icon_path.is_file():
                    err("File does not exists")
                    return    
                
                self.icon_path = self.icon_path.resolve()
            
            self.notification_types_help()
            prompt = f"{Fore.MAGENTA}Duration{Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
            
            try:
                self.duration = int(input(prompt))
                
            except ValueError:
                err("Wrong input")
                warn("You should Enter a number from 1 to 4")
                return
            
            if not self.duration in range(1,5):
                err("Wrong input")
                warn("You should Enter a number from 1 to 4")
                return
        
            if self.duration == 4:
                prompt = f"{Fore.MAGENTA}Custom Duration (ms){Style.RESET_ALL}{Fore.YELLOW} : {Style.RESET_ALL}"
                self.duration = input(prompt)
                
                try:
                    self.duration = int(self.duration)
                    
                except ValueError:
                    err("Wrong input")
                    warn("You should Enter a number")
                    return
            
            self.send_notification(
                title=self.title,
                message=self.massage
            )

            self.custom_type = {
                "icon" : self.icon,
            }
            
        else:
            self.type = self.notification_types[self.type]

    def start(self):
        termilator_input = CustomInput()
    
        while True:
            try:
                prompt = f"{Fore.MAGENTA}nofity{Style.RESET_ALL}{Fore.YELLOW} >>> {Style.RESET_ALL}"
                    
                user_input = termilator_input.get_input(prompt).strip()
            except (EOFError, KeyboardInterrupt):
                print(f"\n{Fore.CYAN}  Returning to Tool...{Style.RESET_ALL}\n")
                return True

            if not user_input:
                continue
            
            parts = shlex.split(user_input)
            command = parts[0].lower()
            
            if command in ["exit" , "quit" , "q" , "0"]:
                print(f"\n{Fore.CYAN}  Returning to Tool...{Style.RESET_ALL}\n")
                return True
            
            if command in ["help" , "?"]:
                self.notify_menu()
                continue
            
            if command == "clear":
                os.system("clear" if os.name == "posix" else "cls")    
                continue
            
            if command == "1":
                self.copy()
                
            elif command == "2":
                self.notification_types_help()

            elif command == "3":
                self.notification_icons_help()
                
            elif command == "4":
                self.notification_duration_help()
                
            elif command == "5":
                self.notification_urgency_help()
                
            elif command == "6":
                self.notification_examples()    
    def send_notification(self , title , message , notification_type="info" , duration=5000 , icon=None):

        notification = self.notification_types.get(
            notification_type.lower()
        )

        if notification is None:
            err("Invalid notification type")
            return

        if icon is None:
            icon = notification["icon"]

        command = [
            "notify-send",
            "--icon", icon,
            "--urgency", notification["urgency"],
            "--expire-time", str(duration),
            title,
            message
        ]

        try:
            subprocess.run(command, check=True)

            print(
                f"{Fore.GREEN}Notification sent successfully!"
                f"{Style.RESET_ALL}"
            )

        except FileNotFoundError:
            err("notify-send is not installed")

        except subprocess.CalledProcessError:
            err("Failed to send notification")
