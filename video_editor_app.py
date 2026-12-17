"""JARVIS Video Studio - a small desktop front end for core.video_tools.

Run it with:
    py video_editor_app.py

It is deliberately separate from the voice assistant: editing a two-hour
lesson is a mouse-and-keyboard job, and this window can stay open beside
JARVIS without either one blocking the other.
"""
from __future__ import annotations

import os
import sys
import threading
import traceback
from datetime import datetime
from pathlib import Path

import tkinter as tk
from tkinter import filedialog, messagebox, ttk

BASE = Path(__file__).resolve().parent
if str(BASE) not in sys.path:
    sys.path.insert(0, str(BASE))

from core import video_tools  # noqa: E402

BG = "#0b0f14"
PANEL = "#121a22"
PANEL_2 = "#18232d"
FG = "#d8f6ff"
MUTED = "#7ea6b3"
ACCENT = "#27e0ff"
ACCENT_DARK = "#0f6f80"
ERROR = "#ff6b81"
OK = "#69f0ae"

VIDEO_TYPES = [
    ("Video files", "*.mp4 *.mkv *.mov *.avi *.webm *.m4v *.flv *.wmv *.ts"),
    ("All files", "*.*"),
]


class VideoStudio(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("JARVIS Video Studio")
        self.geometry("1040x720")
        self.minsize(900, 620)
        self.configure(bg=BG)

        self.var_input = tk.StringVar()
        self.var_output = tk.StringVar()
        self.var_op = tk.StringVar(value="Trim")
        self.var_start = tk.StringVar(value="0")
        self.var_end = tk.StringVar()
        self.var_width = tk.StringVar(value="1280")
        self.var_height = tk.StringVar(value="720")
        self.var_text = tk.StringVar(value="JARVIS")
        self.var_count = tk.StringVar(value="6")

        self.merge_files: list[str] = []
        self.busy = False

        self._style()
        self._build()
        self._on_op_change()

    # ------------------------------------------------------------------ #
    # Look
    # ------------------------------------------------------------------ #
    def _style(self) -> None:
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure(
            "TCombobox",
            fieldbackground=PANEL_2,
            background=PANEL_2,
            foreground=FG,
            arrowcolor=ACCENT,
            bordercolor=PANEL_2,
            lightcolor=PANEL_2,
            darkcolor=PANEL_2,
            selectbackground=PANEL_2,
            selectforeground=FG,
            padding=6,
        )
        style.map(
            "TCombobox",
            fieldbackground=[("readonly", PANEL_2)],
            foreground=[("readonly", FG)],
        )
        style.configure(
            "Vertical.TScrollbar",
            background=PANEL_2,
            troughcolor=BG,
            bordercolor=BG,
            arrowcolor=MUTED,
        )

    def _card(self, parent, title: str) -> tk.Frame:
        outer = tk.Frame(parent, bg=PANEL, highlightbackground="#1e2c38",
                         highlightthickness=1)
        tk.Label(outer, text=title, bg=PANEL, fg=ACCENT,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=14, pady=(12, 4))
        body = tk.Frame(outer, bg=PANEL)
        body.pack(fill="both", expand=True, padx=14, pady=(0, 12))
        return outer, body

    def _entry(self, parent, textvariable, width=40) -> tk.Entry:
        return tk.Entry(
            parent, textvariable=textvariable, width=width,
            bg=PANEL_2, fg=FG, insertbackground=ACCENT,
            relief="flat", highlightthickness=1,
            highlightbackground="#22323f", highlightcolor=ACCENT,
            font=("Consolas", 10),
        )

    def _button(self, parent, text, command, accent=False, width=12) -> tk.Button:
        return tk.Button(
            parent, text=text, command=command, width=width,
            bg=ACCENT if accent else PANEL_2,
            fg="#001014" if accent else FG,
            activebackground="#6cecff" if accent else "#22323f",
            activeforeground="#001014" if accent else FG,
            relief="flat", cursor="hand2",
            font=("Segoe UI", 9, "bold" if accent else "normal"),
            padx=8, pady=6,
        )

    # ------------------------------------------------------------------ #
    # Layout
    # ------------------------------------------------------------------ #
    def _build(self) -> None:
        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=22, pady=(18, 8))
        tk.Label(header, text="JARVIS  VIDEO  STUDIO", bg=BG, fg=FG,
                 font=("Segoe UI", 20, "bold")).pack(side="left")
        tk.Label(header, text="ffmpeg inside  •  no upload  •  no internet needed",
                 bg=BG, fg=MUTED, font=("Segoe UI", 9)).pack(side="left", padx=16, pady=(8, 0))

        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=22, pady=8)
        body.columnconfigure(0, weight=3, uniform="col")
        body.columnconfigure(1, weight=4, uniform="col")
        body.rowconfigure(0, weight=1)

        left = tk.Frame(body, bg=BG)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        right = tk.Frame(body, bg=BG)
        right.grid(row=0, column=1, sticky="nsew", padx=(10, 0))

        # Input file
        card, box = self._card(left, "1  SOURCE VIDEO")
        card.pack(fill="x", pady=(0, 10))
        row = tk.Frame(box, bg=PANEL)
        row.pack(fill="x")
        self._entry(row, self.var_input).pack(side="left", fill="x", expand=True, ipady=5)
        self._button(row, "Browse", self._browse_input, width=8).pack(side="left", padx=(8, 0))

        # Operation
        card, box = self._card(left, "2  OPERATION")
        card.pack(fill="x", pady=10)
        self.op_box = ttk.Combobox(
            box, textvariable=self.var_op, state="readonly",
            values=["Trim", "Merge", "Resize", "Watermark",
                    "Extract audio", "Convert", "Extract frames", "Info"],
            font=("Segoe UI", 10),
        )
        self.op_box.pack(fill="x")
        self.op_box.bind("<<ComboboxSelected>>", lambda _e: self._on_op_change())

        # Options
        card, box = self._card(left, "3  SETTINGS")
        card.pack(fill="both", expand=True, pady=10)
        self.options = tk.Frame(box, bg=PANEL)
        self.options.pack(fill="both", expand=True)

        # Output
        card, box = self._card(left, "4  SAVE AS")
        card.pack(fill="x", pady=10)
        row = tk.Frame(box, bg=PANEL)
        row.pack(fill="x")
        self._entry(row, self.var_output).pack(side="left", fill="x", expand=True, ipady=5)
        self._button(row, "Browse", self._browse_output, width=8).pack(side="left", padx=(8, 0))

        self.run_button = self._button(
            left, "▶   RUN", self._run, accent=True, width=20
        )
        self.run_button.pack(fill="x", pady=(4, 0), ipady=6)

        # Log
        card, box = self._card(right, "ACTIVITY")
        card.pack(fill="both", expand=True)
        self.log = tk.Text(
            box, bg="#070b0f", fg=FG, insertbackground=ACCENT,
            relief="flat", wrap="word", font=("Consolas", 9),
            padx=10, pady=10, state="disabled",
        )
        scroll = ttk.Scrollbar(box, orient="vertical", command=self.log.yview)
        self.log.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        self.log.pack(side="left", fill="both", expand=True)

        self.status = tk.Label(self, text="Ready.", bg=BG, fg=MUTED,
                               font=("Segoe UI", 9), anchor="w")
        self.status.pack(fill="x", padx=24, pady=(0, 12))

        self._log("JARVIS Video Studio ready.")
        self._log("Pick a video, choose an operation, then press RUN.")

    # ------------------------------------------------------------------ #
    # Dynamic options
    # ------------------------------------------------------------------ #
    def _clear_options(self) -> None:
        for child in self.options.winfo_children():
            child.destroy()

    def _labeled(self, parent, text, widget) -> None:
        tk.Label(parent, text=text, bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 9)).pack(anchor="w", pady=(0, 3))
        widget.pack(fill="x", pady=(0, 10))

    def _on_op_change(self) -> None:
        self._clear_options()
        op = self.var_op.get()
        self._suggest_output()

        if op == "Trim":
            self._labeled(self.options, "START (seconds, or mm:ss)",
                          self._entry(self.options, self.var_start))
            self._labeled(self.options, "END (leave empty for the end)",
                          self._entry(self.options, self.var_end))
        elif op == "Resize":
            self._labeled(self.options, "WIDTH", self._entry(self.options, self.var_width))
            self._labeled(self.options, "HEIGHT", self._entry(self.options, self.var_height))
        elif op == "Watermark":
            self._labeled(self.options, "TEXT", self._entry(self.options, self.var_text))
        elif op == "Extract frames":
            self._labeled(self.options, "NUMBER OF FRAMES",
                          self._entry(self.options, self.var_count))
        elif op == "Merge":
            tk.Label(self.options, text="Add the other videos in order. "
                     "The source video above is always first.",
                     bg=PANEL, fg=MUTED, font=("Segoe UI", 9),
                     wraplength=320, justify="left").pack(anchor="w")
            list_frame = tk.Frame(self.options, bg=PANEL)
            list_frame.pack(fill="both", expand=True, pady=8)
            self.merge_list = tk.Listbox(
                list_frame, bg="#070b0f", fg=FG, relief="flat",
                selectbackground=ACCENT_DARK, selectforeground=FG,
                font=("Consolas", 9), height=5,
            )
            self.merge_list.pack(side="left", fill="both", expand=True)
            buttons = tk.Frame(list_frame, bg=PANEL)
            buttons.pack(side="left", padx=(8, 0), fill="y")
            self._button(buttons, "Add", self._add_merge, width=8).pack(pady=2)
            self._button(buttons, "Remove", self._remove_merge, width=8).pack(pady=2)
        elif op == "Info":
            tk.Label(self.options, text="Reads duration, resolution, fps, audio "
                     "and file size. Nothing is written.",
                     bg=PANEL, fg=MUTED, font=("Segoe UI", 9),
                     wraplength=320, justify="left").pack(anchor="w")
        elif op == "Extract audio":
            tk.Label(self.options, text="Saves a mono 64 kbps MP3 next to the "
                     "source unless you choose another path.",
                     bg=PANEL, fg=MUTED, font=("Segoe UI", 9),
                     wraplength=320, justify="left").pack(anchor="w")
        elif op == "Convert":
            tk.Label(self.options, text="Re-encodes to a widely compatible MP4 "
                     "(H.264 + AAC).",
                     bg=PANEL, fg=MUTED, font=("Segoe UI", 9),
                     wraplength=320, justify="left").pack(anchor="w")

    # ------------------------------------------------------------------ #
    # Files
    # ------------------------------------------------------------------ #
    def _browse_input(self) -> None:
        path = filedialog.askopenfilename(title="Choose a video", filetypes=VIDEO_TYPES)
        if path:
            self.var_input.set(path)
            self._suggest_output()
            self._log(f"Source: {path}")

    def _browse_output(self) -> None:
        op = self.var_op.get()
        if op == "Extract frames":
            path = filedialog.askdirectory(title="Choose a folder for the frames")
        else:
            default = self.var_output.get() or ""
            path = filedialog.asksaveasfilename(
                title="Save as", initialfile=Path(default).name if default else "",
                defaultextension=Path(default).suffix if default else ".mp4",
                filetypes=[("MP4 video", "*.mp4"), ("All files", "*.*")],
            )
        if path:
            self.var_output.set(path)

    def _suggest_output(self) -> None:
        source = self.var_input.get().strip()
        if not source:
            return
        p = Path(source)
        op = self.var_op.get()
        suffix = {
            "Trim": "_trimmed",
            "Merge": "_merged",
            "Resize": "_resized",
            "Watermark": "_watermarked",
            "Convert": "_converted",
        }.get(op)
        if op == "Extract audio":
            out = p.with_suffix(".mp3")
        elif op == "Extract frames":
            out = p.with_name(p.stem + "_frames")
        elif op == "Info":
            out = p
        else:
            out = p.with_name(f"{p.stem}{suffix or '_out'}{p.suffix or '.mp4'}")
        self.var_output.set(str(out))

    def _add_merge(self) -> None:
        paths = filedialog.askopenfilenames(title="Add videos", filetypes=VIDEO_TYPES)
        for path in paths:
            if path not in self.merge_files:
                self.merge_files.append(path)
                self.merge_list.insert("end", Path(path).name)
        self._log(f"{len(paths)} file(s) added to the merge list.")

    def _remove_merge(self) -> None:
        selection = list(self.merge_list.curselection())
        for index in reversed(selection):
            self.merge_list.delete(index)
            del self.merge_files[index]

    # ------------------------------------------------------------------ #
    # Run
    # ------------------------------------------------------------------ #
    def _log(self, message: str) -> None:
        stamp = datetime.now().strftime("%H:%M:%S")
        self.log.configure(state="normal")
        self.log.insert("end", f"[{stamp}] {message}\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def _set_status(self, text: str, color: str = MUTED) -> None:
        self.status.configure(text=text, fg=color)

    def _run(self) -> None:
        if self.busy:
            return
        source = self.var_input.get().strip()
        op = self.var_op.get()

        if not source or not Path(source).is_file():
            messagebox.showwarning("No video", "Choose a source video first.")
            return
        if op == "Merge" and not self.merge_files:
            messagebox.showwarning("Nothing to merge", "Add at least one more video.")
            return

        self.busy = True
        self.run_button.configure(state="disabled", text="WORKING...")
        self._set_status("Working - ffmpeg is running. Keep this window open.", ACCENT)
        self._log(f"Starting: {op}")

        threading.Thread(target=self._worker, args=(op, source), daemon=True).start()

    def _worker(self, op: str, source: str) -> None:
        try:
            output = self.var_output.get().strip()
            if op == "Info":
                info = video_tools.probe(source)
                self._ui(
                    self._log,
                    f"Duration {info['duration']:.1f}s | {info['width']}x{info['height']} "
                    f"| {info['fps']:.1f} fps | "
                    f"{'audio' if info['has_audio'] else 'no audio'} | "
                    f"{info['size_mb']:.1f} MB",
                )
                result_path = ""

            elif op == "Trim":
                start = self._seconds(self.var_start.get())
                end_text = self.var_end.get().strip()
                end = self._seconds(end_text) if end_text else None
                result_path = video_tools.trim(source, start, end, output or None)

            elif op == "Merge":
                result_path = video_tools.merge(
                    [source, *self.merge_files], output or None
                )

            elif op == "Resize":
                result_path = video_tools.resize(
                    source, int(self.var_width.get()), int(self.var_height.get()),
                    output or None,
                )

            elif op == "Watermark":
                result_path = video_tools.watermark(
                    source, self.var_text.get(), output or None
                )

            elif op == "Extract audio":
                result_path = video_tools.extract_audio(source, output or None)

            elif op == "Extract frames":
                frames = video_tools.extract_frames(
                    source, output or None, int(self.var_count.get())
                )
                result_path = str(Path(frames[0]).parent) if frames else ""
                self._ui(self._log, f"Saved {len(frames)} frames.")

            elif op == "Convert":
                result_path = video_tools.convert(source, output)

            else:
                raise ValueError(f"unknown operation: {op}")

            if result_path:
                self._ui(self._log, f"Done: {result_path}")
                self._ui(self._set_status, f"Done: {Path(result_path).name}", OK)
            else:
                self._ui(self._set_status, "Done.", OK)

        except Exception as exc:
            detail = f"{type(exc).__name__}: {exc}"
            self._ui(self._log, f"ERROR: {detail}")
            if os.environ.get("JARVIS_DEBUG"):
                self._ui(self._log, traceback.format_exc())
            self._ui(self._set_status, "Failed. See the log for the reason.", ERROR)
        finally:
            self._ui(self._finish)

    def _finish(self) -> None:
        self.busy = False
        self.run_button.configure(state="normal", text="▶   RUN")

    def _ui(self, func, *args) -> None:
        """Run a Tk update on the main thread."""
        self.after(0, lambda: func(*args))

    @staticmethod
    def _seconds(text: str) -> float:
        text = (text or "").strip()
        if not text:
            return 0.0
        if ":" in text:
            parts = [float(p) for p in text.split(":")]
            total = 0.0
            for part in parts:
                total = total * 60 + part
            return total
        return float(text)


def main() -> None:
    app = VideoStudio()
    app.mainloop()


if __name__ == "__main__":
    main()
