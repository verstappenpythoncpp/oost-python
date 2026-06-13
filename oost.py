import os
import platform
import turtle

# Inicializace grafické obrazovky
screen = turtle.Screen()
screen.title("oost 0.5")
screen.setup(width=900, height=700)
screen.bgcolor("black")

# Hlavní želva pro výpis textu systému
t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.penup()

# Želva, která zobrazuje aktuálně psaný text (příkazovou řádku)
input_turtle = turtle.Turtle()
input_turtle.hideturtle()
input_turtle.speed(0)
input_turtle.penup()
input_turtle.color("white")

# Globální proměnná pro uchování rozepsaného příkazu
current_input = ""


def print_to_screen(text, color="green", newline=True):
    """Vypíše statický text na obrazovku systému."""
    t.color(color)
    lines = text.split("\n")
    for line in lines:
        t.write(
            line, move=False, align="left", font=("Courier New", 12, "bold")
        )
        if newline:
            t.sety(t.ycor() - 20)


def update_input_line():
    """Překresluje řádek, na který uživatel právě píše."""
    input_turtle.clear()
    # Pozice zadávání se odvíjí od aktuálního řádku hlavní želvy
    input_turtle.goto(-400, t.ycor())
    input_turtle.write(
        f"> {current_input}_",
        move=False,
        align="left",
        font=("Courier New", 12, "bold"),
    )


def reset_screen():
    """Kompletně vyčistí plochu a vrátí úvodní logo."""
    t.clear()
    input_turtle.clear()
    t.goto(-400, 300)

    header = (
        "  .,.,.        .,.,.       .,.,.,    .,.,.,.,.,.\n"
        " .,.,.,.,.    .,.,.,.,.    .,.,.,.,   .,.,.,.,.,.\n"
        ",.,.  .,.,   ,.,.  .,.,   .,.,.         .,.,.   \n"
        ",.,.  .,.,   ,.,.  .,.,     .,.,.,.     .,.,.   \n"
        " .,.,.,.,.    .,.,.,.,.    .,.,.,.,     .,.,.   \n"
        "  .,.,.        .,.,.       .,.,.,       .,.,.\n\n"
        "WELCOME TO Ondra Os Terminal\n"
        "____________________________"
    )
    print_to_screen(header, "green")
    update_input_line()


def check_screen_overflow():
    """Pokud text dojde na konec obrazovky, automaticky ji vyčistí."""
    if t.ycor() < -300:
        reset_screen()


def process_command():
    """Zpracuje dokončený příkaz po stisknutí klávesy Enter."""
    global current_input
    cmd = current_input.strip()

    # Skryjeme blikající kurzor psaní, posuneme hlavní řádek a vypíšeme příkaz natrvalo
    input_turtle.clear()
    print_to_screen(f"> {cmd}", "white")

    if cmd == "hello":
        print_to_screen("hello")

    elif cmd == "help":
        commands = (
            "Here are all commands:\n"
            "hello\nreset\nexecute\ngit hub\ncredits\n"
            "systeminfo\ndate\nupdate\nexit\nip\nfiles\nforza ferrari"
        )
        print_to_screen(commands, "yellow")

    elif cmd == "reset":
        reset_screen()
        current_input = ""
        return

    elif cmd == "execute":
        print_to_screen("Executing internal sub-system...", "cyan")
        drawing_turtle = turtle.Turtle()
        drawing_turtle.color("cyan")
        drawing_turtle.speed(3)
        for _ in range(4):
            drawing_turtle.forward(50)
            drawing_turtle.left(90)
        drawing_turtle.hideturtle()
        print_to_screen("Execution finished.", "cyan")

    elif cmd == "git hub":
        print_to_screen("username: verstappenpythoncpp")

    elif cmd == "credits":
        print_to_screen("development: verstappenpythoncpp\nspecial: bony-cz")

    elif cmd == "exit":
        print_to_screen("program executed. Closing terminal...", "red")
        screen.bye()
        return

    elif cmd == "systeminfo":
        print_to_screen("you are in oost version 0.5")

    elif cmd == "date":
        print_to_screen("today is monday 18 of may")

    elif cmd == "update":
        print_to_screen("oost version 0.5 is the newest version avalible")

    elif cmd == "ip":
        print_to_screen("your ip is: 1.2.6.8.6.9.3.5.8.1.3.2.")

    elif cmd == "files":
        print_to_screen("verstappen33\nforza ferrari")

    elif cmd == "verstappen33":
        art = (
            "file opened\n"
            ",.,.,.   ,.,.,.\n"
            "    ,.       ,.\n"
            ",.,.,.   ,.,.,.\n"
            "    ,.       ,.\n"
            ",.,.,.   ,.,.,."
        )
        print_to_screen(art, "orange")

    elif cmd == "forza ferrari":
        ferrari = (
            "file opened\n"
            "    .,.   ,.,.,.,.\n"
            "   .,.,.  ,.       .,.,.,.   ,.,.,.   ,.,.,.   ,.,.,.   ,.,.,.\n"
            "   ,. ,.  ,.,.,.   ,.       ,.   ,.   ,.  ,.   ,.      ,.\n"
            "  ,.,.,.  ,.       ,.       ,.   ,.   ,.  ,.        ,. ,\n"
            "  ,.  ,.  ,.       ,.,.,.   ,.,.,.   ,.   ,.  ,.,.,.   ,.,.,.\n"
            "          ==       =========================================\n"
            "                   -----------------------------------------\n"
            "                   ........................................."
        )
        print_to_screen(ferrari, "red")

    elif cmd != "":
        print_to_screen(f"Unknown command: '{cmd}'", "red")

    t.sety(t.ycor() - 10)
    check_screen_overflow()

    # Vynulování vstupu pro další příkaz
    current_input = ""
    update_input_line()


# --- Mapování klávesnice pro psaní bez vyskakovacích oken ---
def press_char(char):
    global current_input
    current_input += char
    update_input_line()


def press_space():
    global current_input
    current_input += " "
    update_input_line()


def press_backspace():
    global current_input
    current_input = current_input[:-1]
    update_input_line()


# Registrace všech standardních znaků klávesnice
chars = "abcdefghijklmnopqrstuvwxyz0123456789.-_"
for c in chars:
    screen.onkey(lambda ch=c: press_char(ch), c)
    screen.onkey(lambda ch=c: press_char(ch.upper()), c.upper())

# Registrace speciálních funkčních kláves
screen.onkey(press_space, "space")
screen.onkey(press_backspace, "BackSpace")
screen.onkey(process_command, "Return")

# Spuštění systému a aktivace sledování klávesnice
reset_screen()
screen.listen()
screen.mainloop()

