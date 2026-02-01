import flet as ft
import random
import time
import threading

def main(page: ft.Page):
    page.title = "Kriyansh's 6-Game Hub"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#0F172A"
    page.padding = 20

    # Simplified data system for Android stability
    state = {
        "coins": 0,
        "unlocked": ["TIC TAC TOE", "NUMBER GUESS"]
    }

    coin_display = ft.Text(f"💰 {state['coins']}", size=24, weight="bold", color="#FACC15")

    def save_stats():
        coin_display.value = f"💰 {state['coins']}"
        page.update()

    def go_home(e):
        page.controls.clear()
        show_menu()
        page.update()

    def play_tictactoe():
        page.controls.clear()
        board = [""] * 9
        turn = ["X"]
        def check_winner():
            wins = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
            for a,b,c in wins:
                if board[a] == board[b] == board[c] and board[a] != "": return board[a]
            return "Draw" if "" not in board else None

        def click(e, i):
            if board[i] == "" and check_winner() is None:
                board[i] = turn[0]
                e.control.text = turn[0]
                e.control.bgcolor = "blue" if turn[0] == "X" else "red"
                turn[0] = "O" if turn[0] == "X" else "X"
                winner = check_winner()
                if winner:
                    if winner in ["X", "O"]:
                        status.value = f"{winner} WINS! +20 Coins"
                        state["coins"] += 20
                        save_stats()
                    else: status.value = "DRAW!"
                else: status.value = f"Turn: {turn[0]}"
                page.update()

        grid = ft.GridView(expand=True, max_extent=100)
        for i in range(9):
            grid.controls.add(ft.ElevatedButton(text="", on_click=lambda e, i=i: click(e, i)))
        status = ft.Text("Turn: X", size=20)
        page.add(ft.IconButton(ft.icons.ARROW_BACK, on_click=go_home), ft.Text("TIC TAC TOE", size=30), status, grid)
        page.update()

    def play_number_guess():
        page.controls.clear()
        secret = random.randint(1, 20)
        lbl = ft.Text("Guess 1-20", size=20)
        txt = ft.TextField(label="Number", width=100)
        def check(e):
            if not txt.value.isdigit(): return
            guess = int(txt.value)
            if guess == secret:
                lbl.value = "CORRECT! +15 Coins"; lbl.color = "green"
                state["coins"] += 15; save_stats()
            else: lbl.value = "Too Low!" if guess < secret else "Too High!"
            page.update()
        page.add(ft.IconButton(ft.icons.ARROW_BACK, on_click=go_home), lbl, txt, ft.ElevatedButton("GUESS", on_click=check))
        page.update()

    def play_rps():
        page.controls.clear()
        res = ft.Text("Choose weapon!", size=20)
        def play(user):
            pc = random.choice(["Rock", "Paper", "Scissors"])
            if user == pc: msg = "Tie!"
            elif (user=="Rock" and pc=="Scissors") or (user=="Paper" and pc=="Rock") or (user=="Scissors" and pc=="Paper"):
                msg = "WIN! +10 Coins"; state["coins"] += 10; save_stats()
            else: msg = "LOSE!"
            res.value = f"PC: {pc}\n{msg}"; page.update()
        btns = ft.Row([ft.ElevatedButton("🪨", on_click=lambda _: play("Rock")), ft.ElevatedButton("📄", on_click=lambda _: play("Paper")), ft.ElevatedButton("✂️", on_click=lambda _: play("Scissors"))])
        page.add(ft.IconButton(ft.icons.ARROW_BACK, on_click=go_home), res, btns)
        page.update()

    def show_menu():
        # Using lowercase icon names which are safer for Android
        games_list = [
            ("TIC TAC TOE", 0, play_tictactoe, ft.icons.GRID_3X3),
            ("NUMBER GUESS", 0, play_number_guess, ft.icons.QUESTION_MARK),
            ("RPS", 50, play_rps, ft.icons.CUT),
        ]
        
        page.add(
            ft.Row([ft.Text("Kriyansh's Hub", size=28, weight="bold"), coin_display], alignment="spaceBetween"),
            ft.Divider()
        )

        for name, cost, func, icon in games_list:
            unlocked = name in state["unlocked"]
            def on_click(e, n=name, c=cost, f=func):
                if n in state["unlocked"]: f()
                elif state["coins"] >= c:
                    state["coins"] -= c; state["unlocked"].append(n); save_stats(); go_home(None)
                page.update()

            page.add(ft.Container(
                content=ft.Row([ft.Icon(icon), ft.Text(name, expand=True), ft.ElevatedButton("PLAY" if unlocked else f"BUY {cost}", on_click=on_click)]),
                bgcolor="#1E293B", padding=10, border_radius=10
            ))
        page.update()

    show_menu()

ft.app(target=main)
