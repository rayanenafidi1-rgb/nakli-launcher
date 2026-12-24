#!/usr/bin/env python3
"""Nakli Launcher: a lightweight front door to the installed Minecraft Launcher."""

from __future__ import annotations

import shutil
import subprocess
import webbrowser
from pathlib import Path
from tkinter import StringVar, Tk, messagebox, ttk

APP_NAME = "Nakli Launcher"
MC_VERSION = "1.21.0"
HOME = Path.home()
GAME_DIR = HOME / ".minecraft"

BG = "#0b1018"
PANEL = "#121b27"
CARD = "#192535"
TEXT = "#edf5ff"
MUTED = "#93a4b8"
ACCENT = "#54e0a0"
BLUE = "#60a5fa"


class NakliLauncher(Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title(APP_NAME)
        self.geometry("980x680")
        self.minsize(760, 560)
        self.configure(bg=BG)
        self.version = StringVar(value=MC_VERSION)
        self.status = StringVar(value="Ready when you are.")
        self._style()
        self._layout()

    def _style(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TFrame", background=BG)
        style.configure("Panel.TFrame", background=PANEL)
        style.configure("Card.TFrame", background=CARD)
        style.configure("TLabel", background=BG, foreground=TEXT, font=("TkDefaultFont", 11))
        style.configure("Panel.TLabel", background=PANEL, foreground=TEXT)
        style.configure("Card.TLabel", background=CARD, foreground=TEXT)
        style.configure("Muted.TLabel", background=BG, foreground=MUTED)
        style.configure("PanelMuted.TLabel", background=PANEL, foreground=MUTED)
        style.configure("CardMuted.TLabel", background=CARD, foreground=MUTED)
        style.configure("Title.TLabel", background=BG, foreground=TEXT, font=("TkDefaultFont", 25, "bold"))
        style.configure("Hero.TLabel", background=PANEL, foreground=TEXT, font=("TkDefaultFont", 18, "bold"))
        style.configure("Big.TLabel", background=CARD, foreground=TEXT, font=("TkDefaultFont", 16, "bold"))
        style.configure("Accent.TButton", background=ACCENT, foreground="#07120d", padding=(18, 12), font=("TkDefaultFont", 11, "bold"))
        style.map("Accent.TButton", background=[("active", "#7bf0b8")])
        style.configure("TButton", background=CARD, foreground=TEXT, padding=(12, 9))
        style.configure("TCombobox", fieldbackground=CARD, background=CARD, foreground=TEXT, padding=8)
        style.map("TCombobox", fieldbackground=[("readonly", CARD)], selectbackground=[("readonly", CARD)], selectforeground=[("readonly", TEXT)])

    def _layout(self) -> None:
        outer = ttk.Frame(self, padding=30)
        outer.pack(fill="both", expand=True)
        top = ttk.Frame(outer)
        top.pack(fill="x", pady=(0, 24))
        ttk.Label(top, text="N", foreground=ACCENT, font=("TkDefaultFont", 24, "bold")).pack(side="left", padx=(0, 12))
        ttk.Label(top, text=APP_NAME, style="Title.TLabel").pack(side="left")
        ttk.Label(top, text="JAVA EDITION  /  READY TO PLAY", style="Muted.TLabel").pack(side="right", pady=12)

        hero = ttk.Frame(outer, style="Panel.TFrame", padding=26)
        hero.pack(fill="x", pady=(0, 18))
        ttk.Label(hero, text="Your next world is one click away.", style="Hero.TLabel").pack(anchor="w")
        ttk.Label(hero, text="Choose Minecraft Java 1.21.0 in the official launcher, then jump in.", style="PanelMuted.TLabel").pack(anchor="w", pady=(8, 22))
        actions = ttk.Frame(hero, style="Panel.TFrame")
        actions.pack(fill="x")
        self.version_box = ttk.Combobox(actions, textvariable=self.version, values=(MC_VERSION,), width=11, state="readonly")
        self.version_box.pack(side="left", padx=(0, 12))
        ttk.Button(actions, text="Open Minecraft Launcher", style="Accent.TButton", command=self._open_launcher).pack(side="left")
        ttk.Button(actions, text="Open Minecraft folder", command=self._open_game_folder).pack(side="left", padx=10)

        cards = ttk.Frame(outer)
        cards.pack(fill="both", expand=True, pady=(2, 0))
        self._card(cards, "01", "Install the version", "In Minecraft Launcher, open Installations, create an installation, and choose 1.21.0.", 0)
        self._card(cards, "02", "Play offline", "Sign in and launch 1.21.0 once while online. After that, the official launcher may offer offline play when you have no connection.", 1)
        self._card(cards, "03", "No add-ons", "This build stays focused on opening Minecraft. It does not search for or install mods.", 2)

        foot = ttk.Frame(outer)
        foot.pack(fill="x", pady=(18, 0))
        ttk.Label(foot, textvariable=self.status, style="Muted.TLabel").pack(side="left")
        ttk.Button(foot, text="Minecraft help", command=lambda: webbrowser.open("https://help.minecraft.net/")).pack(side="right")
        ttk.Label(outer, text="Nakli Launcher opens the installed Minecraft launcher. A valid Minecraft account is still required.", style="Muted.TLabel").pack(anchor="w", pady=(12, 0))

    def _card(self, parent: ttk.Frame, number: str, title: str, body: str, column: int) -> None:
        card = ttk.Frame(parent, style="Card.TFrame", padding=19)
        card.grid(row=0, column=column, sticky="nsew", padx=(0 if column == 0 else 7, 7 if column < 2 else 0))
        ttk.Label(card, text=number, background=CARD, foreground=BLUE, font=("TkDefaultFont", 10, "bold")).pack(anchor="w")
        ttk.Label(card, text=title, style="Big.TLabel").pack(anchor="w", pady=(10, 8))
        ttk.Label(card, text=body, style="CardMuted.TLabel", wraplength=240, justify="left").pack(anchor="w")
        parent.columnconfigure(column, weight=1, uniform="cards")

    def _open_launcher(self) -> None:
        candidates = ("minecraft-launcher", "minecraft-launcher-gtk", "prismlauncher")
        command = next((shutil.which(item) for item in candidates if shutil.which(item)), None)
        if command:
            subprocess.Popen([command], start_new_session=True)
            self.status.set("Minecraft Launcher opened. Choose installation 1.21.0 there.")
            return
        messagebox.showinfo("Minecraft Launcher not found", "Install the official Minecraft Launcher first, then open it here. Nakli Launcher does not include Minecraft itself.")

    def _open_game_folder(self) -> None:
        GAME_DIR.mkdir(parents=True, exist_ok=True)
        opener = shutil.which("xdg-open")
        if opener:
            subprocess.Popen([opener, str(GAME_DIR)], start_new_session=True)
            self.status.set(f"Opened {GAME_DIR}")
        else:
            self.status.set(str(GAME_DIR))


if __name__ == "__main__":
    NakliLauncher().mainloop()
