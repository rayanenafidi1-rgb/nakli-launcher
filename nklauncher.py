#!/usr/bin/env python3
"""Nakli Launcher: a small Modrinth browser and Minecraft profile helper."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import threading
import webbrowser
from pathlib import Path
from tkinter import END, StringVar, Tk, messagebox, ttk

import requests

APP_NAME = "Nakli Launcher"
MC_VERSION = "1.21.10"
API = "https://api.modrinth.com/v2/search"
USER_AGENT = "NakliLauncher/0.1.0 (desktop companion)"
HOME = Path.home()
GAME_DIR = HOME / ".minecraft"
CONFIG_DIR = Path(os.environ.get("XDG_CONFIG_HOME", HOME / ".config")) / "nakli-launcher"
CONFIG_FILE = CONFIG_DIR / "profile.json"

BG = "#10151d"
PANEL = "#171f2a"
CARD = "#1d2835"
TEXT = "#eaf0f6"
MUTED = "#9ba9b9"
ACCENT = "#55d89a"


def get_profile() -> dict:
    try:
        return json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"username": "Player"}


def save_profile(name: str) -> None:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    CONFIG_FILE.write_text(json.dumps({"username": name}, indent=2), encoding="utf-8")


def search_modrinth(query: str, kind: str) -> list[dict]:
    facets = [[f"project_type:{kind}"], [f"versions:{MC_VERSION}"]]
    response = requests.get(
        API,
        params={"query": query, "facets": json.dumps(facets), "limit": 20, "index": "relevance"},
        headers={"User-Agent": USER_AGENT}, timeout=18,
    )
    response.raise_for_status()
    return response.json().get("hits", [])


class NakliLauncher(Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Nakli Launcher")
        self.geometry("1040x720")
        self.minsize(780, 560)
        self.configure(bg=BG)
        self.profile = get_profile()
        self.kind = "mod"
        self.results: list[dict] = []
        self._style()
        self._layout()

    def _style(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TFrame", background=BG)
        style.configure("Panel.TFrame", background=PANEL)
        style.configure("TLabel", background=BG, foreground=TEXT, font=("TkDefaultFont", 10))
        style.configure("Panel.TLabel", background=PANEL, foreground=TEXT)
        style.configure("Muted.TLabel", background=BG, foreground=MUTED)
        style.configure("PanelMuted.TLabel", background=PANEL, foreground=MUTED)
        style.configure("Title.TLabel", background=BG, foreground=TEXT, font=("TkDefaultFont", 22, "bold"))
        style.configure("Accent.TButton", background=ACCENT, foreground="#07130d", padding=(14, 9), font=("TkDefaultFont", 10, "bold"))
        style.map("Accent.TButton", background=[("active", "#77eab2")])
        style.configure("TButton", background=CARD, foreground=TEXT, padding=(10, 7))
        style.configure("TEntry", fieldbackground=CARD, foreground=TEXT, insertcolor=TEXT, padding=8)
        style.configure("TNotebook", background=BG, borderwidth=0)
        style.configure("TNotebook.Tab", background=PANEL, foreground=MUTED, padding=(16, 9))
        style.map("TNotebook.Tab", background=[("selected", CARD)], foreground=[("selected", TEXT)])
        style.configure("Treeview", background=CARD, fieldbackground=CARD, foreground=TEXT, rowheight=68, borderwidth=0)
        style.configure("Treeview.Heading", background=PANEL, foreground=MUTED, padding=8)
        style.map("Treeview", background=[("selected", "#28483c")])

    def _layout(self) -> None:
        outer = ttk.Frame(self, padding=24)
        outer.pack(fill="both", expand=True)
        top = ttk.Frame(outer)
        top.pack(fill="x", pady=(0, 18))
        ttk.Label(top, text="AZ", foreground=ACCENT, font=("TkDefaultFont", 22, "bold")).pack(side="left", padx=(0, 12))
        ttk.Label(top, text="Nakli Launcher", style="Title.TLabel").pack(side="left")
        ttk.Label(top, text="JAVA EDITION  ·  1.21.10", style="Muted.TLabel").pack(side="right", pady=10)

        hero = ttk.Frame(outer, style="Panel.TFrame", padding=18)
        hero.pack(fill="x", pady=(0, 16))
        left = ttk.Frame(hero, style="Panel.TFrame")
        left.pack(side="left", fill="x", expand=True)
        ttk.Label(left, text="Your offline profile", style="PanelMuted.TLabel").pack(anchor="w")
        row = ttk.Frame(left, style="Panel.TFrame")
        row.pack(anchor="w", pady=(8, 0))
        self.username = StringVar(value=self.profile.get("username", "Player"))
        ttk.Entry(row, textvariable=self.username, width=22).pack(side="left")
        ttk.Button(row, text="Save profile", command=self._save_profile).pack(side="left", padx=8)
        ttk.Label(hero, text="Offline name is saved on this device", style="PanelMuted.TLabel").pack(side="right", padx=(18, 8))
        ttk.Button(hero, text="Open Minecraft Launcher", style="Accent.TButton", command=self._open_launcher).pack(side="right")

        self.status = StringVar(value="Search Modrinth for Java 1.21.10 mods and resource packs.")
        ttk.Label(outer, textvariable=self.status, style="Muted.TLabel").pack(anchor="w", pady=(0, 8))
        self.tabs = ttk.Notebook(outer)
        self.tabs.pack(fill="both", expand=True)
        self.mods_tab = ttk.Frame(self.tabs)
        self.skins_tab = ttk.Frame(self.tabs)
        self.tabs.add(self.mods_tab, text="  Mods  ")
        self.tabs.add(self.skins_tab, text="  Skins & packs  ")
        self._build_search(self.mods_tab, "mod")
        self._build_search(self.skins_tab, "resourcepack")
        note = ttk.Label(outer, text="Skins: Modrinth lists resource packs; player skins are managed in Minecraft.  ·  1 GB total RAM cannot guarantee smooth play.", style="Muted.TLabel")
        note.pack(anchor="w", pady=(12, 0))

    def _build_search(self, parent: ttk.Frame, kind: str) -> None:
        bar = ttk.Frame(parent, padding=(0, 10, 0, 12))
        bar.pack(fill="x")
        query = StringVar()
        entry = ttk.Entry(bar, textvariable=query)
        entry.pack(side="left", fill="x", expand=True)
        entry.bind("<Return>", lambda _event: self._search(kind, query.get()))
        ttk.Button(bar, text="Search Modrinth", style="Accent.TButton", command=lambda: self._search(kind, query.get())).pack(side="left", padx=(10, 0))
        if kind == "mod":
            ttk.Label(parent, text="Lightweight setup searches to try: Sodium · Lithium · FerriteCore", style="Muted.TLabel").pack(anchor="w", pady=(0, 8))
        tree = ttk.Treeview(parent, columns=("description", "downloads"), show="tree headings", selectmode="browse")
        tree.heading("#0", text="Project")
        tree.heading("description", text="About")
        tree.heading("downloads", text="Downloads")
        tree.column("#0", width=220, stretch=False)
        tree.column("description", width=520, stretch=True)
        tree.column("downloads", width=100, anchor="e", stretch=False)
        tree.pack(fill="both", expand=True)
        tree.bind("<Double-1>", lambda _e, t=tree: self._open_project(t))
        buttons = ttk.Frame(parent, padding=(0, 10, 0, 0))
        buttons.pack(fill="x")
        ttk.Button(buttons, text="Open project page", command=lambda t=tree: self._open_project(t)).pack(side="left")
        ttk.Button(buttons, text="Install selected", command=lambda t=tree, k=kind: self._install(t, k)).pack(side="left", padx=8)
        setattr(self, f"tree_{kind}", tree)

    def _save_profile(self) -> None:
        name = self.username.get().strip()
        if not name or len(name) > 16 or not name.replace("_", "").isalnum():
            messagebox.showerror("Invalid name", "Use 1–16 letters, numbers, or underscores.")
            return
        save_profile(name)
        self.profile["username"] = name
        self.status.set(f"Saved offline profile: {name}")

    def _open_launcher(self) -> None:
        candidates = ["minecraft-launcher", "minecraft-launcher-gtk", "prismlauncher", "prismlauncher-nightly"]
        command = next((shutil.which(item) for item in candidates if shutil.which(item)), None)
        if command:
            subprocess.Popen([command], start_new_session=True)
            self.status.set("Opened the installed Minecraft launcher. Sign in there to verify game ownership.")
        else:
            messagebox.showinfo("Minecraft launcher not found", "Install the official Minecraft Launcher or Prism Launcher, then use this button to open it.")

    def _search(self, kind: str, query: str) -> None:
        tree: ttk.Treeview = getattr(self, f"tree_{kind}")
        self.kind = kind
        self.status.set("Searching Modrinth…")
        for item in tree.get_children():
            tree.delete(item)

        def work() -> None:
            try:
                hits = search_modrinth(query.strip(), kind)
                self.after(0, lambda: self._show_results(tree, hits, kind))
            except requests.RequestException as exc:
                self.after(0, lambda exc=exc: self.status.set(f"Modrinth search failed: {exc}"))
            except (ValueError, KeyError) as exc:
                self.after(0, lambda exc=exc: self.status.set(f"Could not read Modrinth results: {exc}"))
        threading.Thread(target=work, daemon=True).start()

    def _show_results(self, tree: ttk.Treeview, hits: list[dict], kind: str) -> None:
        self.results = hits
        for i, hit in enumerate(hits):
            description = " ".join(hit.get("description", "").split())
            if len(description) > 110:
                description = description[:107] + "…"
            tree.insert("", END, iid=str(i), text=hit.get("title", hit.get("slug", "Untitled")), values=(description, f"{hit.get('downloads', 0):,}"))
        self.status.set(f"Found {len(hits)} {kind if kind == 'mod' else 'resource pack'} projects for Java {MC_VERSION}.")

    def _selected_hit(self, tree: ttk.Treeview) -> dict | None:
        selected = tree.selection()
        return self.results[int(selected[0])] if selected else None

    def _open_project(self, tree: ttk.Treeview) -> None:
        hit = self._selected_hit(tree)
        if hit:
            webbrowser.open(hit.get("project_url", f"https://modrinth.com/{hit.get('project_type', 'mod')}/{hit.get('slug', '')}"))

    def _install(self, tree: ttk.Treeview, kind: str) -> None:
        hit = self._selected_hit(tree)
        if not hit:
            messagebox.showinfo("Choose a project", "Select a search result first.")
            return
        project_type = hit.get("project_type", kind)
        folder = GAME_DIR / ("mods" if project_type == "mod" else "resourcepacks")
        folder.mkdir(parents=True, exist_ok=True)
        url = hit.get("latest_version")
        if not url:
            self.status.set("Opening Modrinth: select a compatible file on the project page.")
            webbrowser.open(hit.get("project_url", "https://modrinth.com"))
            return

        self.status.set("Getting the latest compatible file…")
        def work() -> None:
            try:
                versions = requests.get(f"https://api.modrinth.com/v2/project/{hit['project_id']}/version", headers={"User-Agent": USER_AGENT}, timeout=18)
                versions.raise_for_status()
                version = next((v for v in versions.json() if MC_VERSION in v.get("game_versions", [])), None)
                if not version or not version.get("files"):
                    raise ValueError("No file for Java 1.21.10 was found.")
                file = next((item for item in version["files"] if item.get("primary")), version["files"][0])
                response = requests.get(file["url"], headers={"User-Agent": USER_AGENT}, timeout=60)
                response.raise_for_status()
                target = folder / Path(file["filename"]).name
                target.write_bytes(response.content)
                self.after(0, lambda: self.status.set(f"Installed {target.name} in {folder}"))
            except (requests.RequestException, ValueError, KeyError) as exc:
                self.after(0, lambda exc=exc: self.status.set(f"Install failed: {exc}"))
        threading.Thread(target=work, daemon=True).start()


if __name__ == "__main__":
    NakliLauncher().mainloop()
