import os
import sys
import time
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

def clear_screen():
    """Clears the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    """Displays the professional ASCII banner for the tool."""
    banner = f"""
{Fore.CYAN}{Style.BRIGHT}
  _   _      _                      _      _____                                 
 | \\ | |    | |                    | |    / ____|                                
 |  \\| | ___| |___      _____  _ __| | __| (___   ___ __ _ _ __  _ __   ___ _ __ 
 | . ` |/ _ \\ __\\ \\ /\\ / / _ \\| '__| |/ / \\___ \\ / __/ _` | '_ \\| '_ \\ / _ \\ '__|
 | |\\  |  __/ |_ \\ V  V / (_) | |  |   <  ____) | (_| (_| | | | | | | |  __/ |   
 |_| \\_|\\___|\\__| \\_/\\_/ \\___/|_|  |_|\\_\\|_____/ \\___\\__,_|_| |_|_| |_|\\___|_|   
                                                                                 
{Fore.YELLOW}  Port Analyzer & Network Diagnostic Tool
{Fore.WHITE}  Developed by: Faisal Maad
{Style.RESET_ALL}
    """
    print(banner)

def print_header(title: str):
    """Prints a styled section header."""
    print(f"\n{Fore.BLUE}{Style.BRIGHT}{'=' * 50}")
    print(f"{Fore.CYAN} {title.upper()}")
    print(f"{Fore.BLUE}{'=' * 50}{Style.RESET_ALL}\n")

def print_success(message: str):
    print(f"{Fore.GREEN}[+] {message}")

def print_warning(message: str):
    print(f"{Fore.YELLOW}[!] {message}")

def print_error(message: str):
    print(f"{Fore.RED}[x] {message}")

def print_info(message: str):
    print(f"{Fore.CYAN}[i] {message}")

def get_valid_input(prompt: str, valid_options: list = None, type_cast=str, default=None):
    """
    Safely gets user input, optionally enforcing valid options or type casting.
    """
    while True:
        try:
            val = input(f"{Fore.WHITE}{Style.BRIGHT}{prompt}{Style.RESET_ALL}")
            if not val and default is not None:
                return default
            
            val = type_cast(val)
            
            if valid_options and val not in valid_options:
                print_error(f"Invalid option. Please choose from: {', '.join(map(str, valid_options))}")
                continue
                
            return val
        except ValueError:
            print_error(f"Invalid input type. Please enter a valid {type_cast.__name__}.")
        except KeyboardInterrupt:
            print_error("\nOperation cancelled by user.")
            sys.exit(0)

def draw_progress_bar(iteration, total, prefix='', suffix='', decimals=1, length=50, fill='█', print_end="\r"):
    """
    Call in a loop to create terminal progress bar
    """
    percent = ("{0:." + str(decimals) + "f}").format(100 * (iteration / float(total)))
    filled_length = int(length * iteration // total)
    bar = fill * filled_length + '-' * (length - filled_length)
    print(f'\r{Fore.CYAN}{prefix} |{bar}| {percent}% {suffix}{Style.RESET_ALL}', end=print_end)
    # Print New Line on Complete
    if iteration == total: 
        print()
