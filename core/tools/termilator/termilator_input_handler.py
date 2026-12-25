"""
termilator_input_handler.py - N-toolkit entry point for Termilator Tool
"""

import sys
import os
import importlib.util
import pyfiglet
import shlex

from colorama import Fore , Style

# Add project root to sys.path so we can import CustomInput
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
from src.services.custom_input import CustomInput

TOOL_DIR = os.path.dirname(os.path.abspath(__file__))


def _load_module(filename , module_name):
    """Helper to dynamically load the tool's core logic."""
    filepath = os.path.join(TOOL_DIR, filename)
    spec = importlib.util.spec_from_file_location(module_name,filepath)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


termilator = _load_module("termilator.py" , "termilator_core")
validator = _load_module("termilator_validators.py" , "termilator_validator")

def execute_command(command: str , args: list):
    if command == "color":
        if len(args) != 1:
            termilator.err("Wrong usage")
            termilator.warn("   color <hex code>")
            termilator.warn("   color palette")
            return
            
        hex = args[0]
        Color = termilator.Color()
        if hex == "palette":
            Color.color_palette()

        else:
            Color.hex_color(hex)

    if command == "ascii":
        ascii = termilator.ASCII()
        
        ascii.start()
        
    if command == "banner":
        banner = termilator.Banner_Creator()
        
        banner.start()
        
    if command == "progress":
        progress = termilator.ProgressManager()
        
        progress.start()
        
    if command == "spinner":
        spinner = termilator.SpinnerManager()
        
        spinner.start()

    if command == "clipboard":
        clipboard = termilator.ClipBoard()
        
        clipboard.start()

    if command == "notify":
        notify = termilator.Notify()
        
        notify.start()
    
def show_help():
    print(f"\n{Fore.CYAN}{Style.BRIGHT}  Terminal Toolkit Help{Style.RESET_ALL}")
    print(f"  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}")

    print(f"  {Fore.MAGENTA}Features:{Style.RESET_ALL}")
    print(f"  {Fore.YELLOW}color{Style.RESET_ALL}                      Display color palette and color codes")
    print(f"  {Fore.YELLOW}ascii{Style.RESET_ALL}                      Generate ASCII art text")
    print(f"  {Fore.YELLOW}banner{Style.RESET_ALL}                     Display styled terminal banners")
    print(f"  {Fore.YELLOW}progress{Style.RESET_ALL}                   Display a progress bar")
    print(f"  {Fore.YELLOW}spinner{Style.RESET_ALL}                    Display an animated loading spinner")
    print(f"  {Fore.YELLOW}table{Style.RESET_ALL}                      Create and display formatted tables")
    print(f"  {Fore.YELLOW}clipboard{Style.RESET_ALL}                  Copy text to or read from clipboard")
    print(f"  {Fore.YELLOW}notify{Style.RESET_ALL}                     Send desktop notifications")

    print(f"\n  {Fore.MAGENTA}System:{Style.RESET_ALL}")
    print(f"  {Fore.YELLOW}help{Style.RESET_ALL}                       Show this help")
    print(f"  {Fore.YELLOW}clear{Style.RESET_ALL}                      Clear screen")
    print(f"  {Fore.YELLOW}exit{Style.RESET_ALL}                       Return to N-Toolkit")

    print(f"  {Fore.YELLOW}{'─' * 50}{Style.RESET_ALL}\n")
    

def start(args: list):
    """Entry point called by N-Toolkit."""
    
    art = pyfiglet.figlet_format("Termilator", font="slant")
    palette = [Fore.RED, Fore.MAGENTA, Fore.BLUE, Fore.CYAN]
    for i, line in enumerate(art.splitlines()):
        print(f"{palette[i % len(palette)]}{line}{Style.RESET_ALL}")

    print(f"{Fore.MAGENTA}{Style.BRIGHT}\n  ╭──────────── Termilator Tool ───────────╮{Style.RESET_ALL}")
    print(f"{Fore.MAGENTA}  │ Type 'help' for commands.              │{Style.RESET_ALL}")
    print(f"{Fore.MAGENTA}  │ Type 'exit' to return to N-Toolkit     │{Style.RESET_ALL}")
    print(f"{Fore.MAGENTA}  ╰────────────────────────────────────────╯{Style.RESET_ALL}\n")

    if args:
        command = args[0].lower()
        if command in ("help", "?"):
            show_help()
        else:
            execute_command(command, args[1:])

    termilator_input = CustomInput()
    
    while True:
        try:
            prompt = f"{Fore.MAGENTA}Termilator{Style.RESET_ALL}{Fore.YELLOW} ❯ {Style.RESET_ALL}"
                
            user_input = termilator_input.get_input(prompt).strip()
        except (EOFError, KeyboardInterrupt):
            print(f"\n{Fore.CYAN}  Returning to N-Toolkit...{Style.RESET_ALL}\n")
            return True

        if not user_input:
            continue
        
        parts = shlex.split(user_input)
        command = parts[0].lower()
        command_args = parts[1:]
        
        if command in ["exit" , "quit" , "q"]:
            print(f"\n{Fore.CYAN}  Returning to N-Toolkit...{Style.RESET_ALL}\n")
            return True
        
        if command in ["help" , "?"]:
            show_help()
            continue
        
        if command == "clear":
            os.system("clear" if os.name == "posix" else "cls")    
            continue

        execute_command(command , command_args)
