import curses
from curses import wrapper




def main (stdscr,):
    name = input("Enter Your Name Dear Honey!: ")
    greet = "Hello World!"
    stdscr.clear()
    stdscr.addstr("greet , name")
    stdscr.addstr(f"How Are You Dear MR.{name}!")
    stdscr.addstr("Hope You Are Great")
    stdscr.refresh()
    stdscr.getkey()


if __name__ == "__main__":
    
    wrapper(main)


