"""app.py — Dynamics to CC11 Automation Tool (GUI).

Standalone tkinter application that:
    1. Imports a MusicXML file
    2. Extracts dynamics (pp, p, f, …) and hairpins (crescendo/diminuendo)
    3. Lets the user choose curve type and edit dynamics→CC11 mapping
    4. Previews the CC11 timeline as a matplotlib plot
    5. Exports a multi-track MIDI file with CC11 on each part
"""

from __future__ import annotations

import sys
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk
from typing import Dict, List, Optional, Tuple

import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from .curve_engine import (
    DEFAULT_DYNAMICS_MAP,
    CurveType,
    build_cc11_timeline,
    interpolate_cc11,
    apply_curve,
)
from .midi_writer import write_midi
from .xml_parser import ScoreData, parse_musicxml, build_events_for_part

# ── Colours for per-part curves ──────────────────────────────────────────
PART_COLORS = ["#2196F3", "#F44336", "#4CAF50", "#FF9800",
               "#9C27B0", "#00BCD4", "#795548", "#607D8B"]


class DynamicsToCC11App:
    """Main application window."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Dynamics → CC11 Automation")
        self.root.geometry("1100x720")
        self.root.minsize(900, 600)

        self.score_data: Optional[ScoreData] = None
        self.filepath: Optional[str] = None

        # Dynamics mapping (editable)
        self.dynamics_map: Dict[str, tk.IntVar] = {}
        for dyn, val in DEFAULT_DYNAMICS_MAP.items():
            self.dynamics_map[dyn] = tk.IntVar(value=val)

        # Curve type
        self.curve_var = tk.StringVar(value=CurveType.LINEAR.value)

        # Step transition ticks
        self.step_ticks_var = tk.IntVar(value=48)

        # Part visibility checkboxes
        self.part_vars: Dict[str, tk.BooleanVar] = {}

        self._build_ui()

    # ── UI Construction ──────────────────────────────────────────────────

    def _build_ui(self) -> None:
        # Main horizontal paned window
        paned = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        paned.pack(fill=tk.BOTH, expand=True, padx=6, pady=6)

        # ── Left panel (controls) ────────────────────────────────────────
        left = ttk.Frame(paned, width=280)
        paned.add(left, weight=0)

        # Import button
        ttk.Button(
            left, text="Import MusicXML…", command=self._on_import
        ).pack(fill=tk.X, padx=4, pady=(4, 8))

        # File label
        self.file_label = ttk.Label(left, text="No file loaded", wraplength=250)
        self.file_label.pack(fill=tk.X, padx=4)

        ttk.Separator(left, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=8)

        # Parts section
        ttk.Label(left, text="Parts", font=("", 11, "bold")).pack(
            anchor=tk.W, padx=4
        )
        self.parts_frame = ttk.Frame(left)
        self.parts_frame.pack(fill=tk.X, padx=4)

        ttk.Separator(left, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=8)

        # Curve type
        ttk.Label(left, text="Curve Type", font=("", 11, "bold")).pack(
            anchor=tk.W, padx=4
        )
        curve_frame = ttk.Frame(left)
        curve_frame.pack(fill=tk.X, padx=4)
        for ct in CurveType:
            ttk.Radiobutton(
                curve_frame,
                text=ct.value,
                variable=self.curve_var,
                value=ct.value,
                command=self._on_settings_change,
            ).pack(anchor=tk.W)

        ttk.Separator(left, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=8)

        # Step transition ticks
        step_frame = ttk.Frame(left)
        step_frame.pack(fill=tk.X, padx=4)
        ttk.Label(step_frame, text="Step transition (ticks):").pack(
            side=tk.LEFT
        )
        step_spin = ttk.Spinbox(
            step_frame, from_=1, to=480, width=6,
            textvariable=self.step_ticks_var,
            command=self._on_settings_change,
        )
        step_spin.pack(side=tk.LEFT, padx=4)
        step_spin.bind("<Return>", lambda e: self._on_settings_change())

        ttk.Separator(left, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=8)

        # Export button
        ttk.Button(
            left, text="Export MIDI…", command=self._on_export
        ).pack(fill=tk.X, padx=4, pady=4)

        # Status
        self.status_label = ttk.Label(left, text="Ready", foreground="gray")
        self.status_label.pack(fill=tk.X, padx=4, pady=(8, 4))

        # ── Right panel ──────────────────────────────────────────────────
        right = ttk.Frame(paned)
        paned.add(right, weight=1)

        # Top: matplotlib plot
        self.fig = Figure(figsize=(7, 3.5), dpi=100)
        self.ax = self.fig.add_subplot(111)
        self.ax.set_title("CC11 Timeline Preview")
        self.ax.set_xlabel("Beats (quarter notes)")
        self.ax.set_ylabel("CC11")
        self.ax.set_ylim(-2, 130)
        self.fig.tight_layout()

        self.canvas = FigureCanvasTkAgg(self.fig, master=right)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, pady=(0, 4))

        # Bottom: curve shape mini-preview + dynamics table side by side
        bottom = ttk.Frame(right)
        bottom.pack(fill=tk.X, padx=4, pady=(0, 4))

        # Curve shape mini-preview
        curve_preview_frame = ttk.LabelFrame(bottom, text="Curve Shape")
        curve_preview_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 4))

        self.fig_curve = Figure(figsize=(3, 2), dpi=90)
        self.ax_curve = self.fig_curve.add_subplot(111)
        self.ax_curve.set_xlim(0, 1)
        self.ax_curve.set_ylim(0, 1)
        self.ax_curve.set_xlabel("t")
        self.ax_curve.set_ylabel("f(t)")
        self.fig_curve.tight_layout()

        self.canvas_curve = FigureCanvasTkAgg(self.fig_curve, master=curve_preview_frame)
        self.canvas_curve.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # Dynamics mapping table
        dyn_frame = ttk.LabelFrame(bottom, text="Dynamics → CC11")
        dyn_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(4, 0))

        # Column headers
        ttk.Label(dyn_frame, text="Dyn", font=("", 10, "bold")).grid(
            row=0, column=0, padx=4, pady=2
        )
        ttk.Label(dyn_frame, text="CC11", font=("", 10, "bold")).grid(
            row=0, column=1, padx=4, pady=2
        )

        display_order = ["ppp", "pp", "p", "mp", "mf", "f", "ff", "fff"]
        for i, dyn in enumerate(display_order):
            if dyn in self.dynamics_map:
                ttk.Label(dyn_frame, text=dyn, font=("", 10)).grid(
                    row=i + 1, column=0, padx=4, pady=1, sticky=tk.W
                )
                spin = ttk.Spinbox(
                    dyn_frame, from_=0, to=127, width=5,
                    textvariable=self.dynamics_map[dyn],
                    command=self._on_settings_change,
                )
                spin.grid(row=i + 1, column=1, padx=4, pady=1)
                spin.bind("<Return>", lambda e: self._on_settings_change())

        self._update_curve_preview()

    # ── Event Handlers ───────────────────────────────────────────────────

    def _on_import(self) -> None:
        filepath = filedialog.askopenfilename(
            title="Select MusicXML file",
            filetypes=[
                ("MusicXML", "*.musicxml *.xml *.mxl"),
                ("All files", "*.*"),
            ],
        )
        if not filepath:
            return

        self.status_label.config(text="Parsing…", foreground="orange")
        self.root.update_idletasks()

        try:
            self.score_data = parse_musicxml(filepath)
            self.filepath = filepath
        except Exception as e:
            messagebox.showerror("Parse Error", str(e))
            self.status_label.config(text="Error", foreground="red")
            return

        self.file_label.config(
            text=Path(filepath).name
        )

        # Rebuild parts checkboxes
        for w in self.parts_frame.winfo_children():
            w.destroy()
        self.part_vars.clear()

        for pdata in self.score_data.parts:
            var = tk.BooleanVar(value=True)
            self.part_vars[pdata.part_name] = var
            cb = ttk.Checkbutton(
                self.parts_frame,
                text=pdata.part_name,
                variable=var,
                command=self._on_settings_change,
            )
            cb.pack(anchor=tk.W)

        self.status_label.config(
            text=f"Loaded — {len(self.score_data.parts)} parts, "
                 f"tempo={self.score_data.tempo_bpm} BPM",
            foreground="green",
        )
        self._update_plot()

    def _on_settings_change(self) -> None:
        self._update_curve_preview()
        self._update_plot()

    def _on_export(self) -> None:
        if self.score_data is None:
            messagebox.showwarning("No Score", "Import a MusicXML file first.")
            return

        default_name = Path(self.filepath).stem + "_cc11.mid" if self.filepath else "output_cc11.mid"

        output_path = filedialog.asksaveasfilename(
            title="Export MIDI",
            defaultextension=".mid",
            initialfile=default_name,
            filetypes=[("MIDI", "*.mid"), ("All files", "*.*")],
        )
        if not output_path:
            return

        try:
            timelines = self._compute_all_timelines()
            part_notes = self._collect_notes()
            write_midi(
                timelines=timelines,
                ticks_per_beat=self.score_data.ticks_per_beat,
                tempo_bpm=self.score_data.tempo_bpm,
                output_path=output_path,
                notes=part_notes,
            )
            self.status_label.config(
                text=f"Exported: {Path(output_path).name}",
                foreground="green",
            )
        except Exception as e:
            messagebox.showerror("Export Error", str(e))
            self.status_label.config(text="Export failed", foreground="red")

    # ── Computation ──────────────────────────────────────────────────────

    def _get_dynamics_map(self) -> Dict[str, int]:
        return {dyn: var.get() for dyn, var in self.dynamics_map.items()}

    def _get_curve_type(self) -> CurveType:
        val = self.curve_var.get()
        for ct in CurveType:
            if ct.value == val:
                return ct
        return CurveType.LINEAR

    def _compute_all_timelines(self) -> Dict[str, List[Tuple[int, int]]]:
        """Compute CC11 timelines for all visible parts."""
        if self.score_data is None:
            return {}

        dmap = self._get_dynamics_map()
        curve = self._get_curve_type()
        step_ticks = self.step_ticks_var.get()
        tpb = self.score_data.ticks_per_beat

        timelines: Dict[str, List[Tuple[int, int]]] = {}
        for pdata in self.score_data.parts:
            if not self.part_vars.get(pdata.part_name, tk.BooleanVar(value=True)).get():
                continue

            events, total_ticks = build_events_for_part(pdata, dmap, tpb)
            timeline = build_cc11_timeline(
                events, total_ticks, curve, step_ticks
            )
            timelines[pdata.part_name] = timeline

        return timelines

    def _collect_notes(self) -> Dict[str, list]:
        """Collect NoteEvent lists for all visible parts."""
        if self.score_data is None:
            return {}
        result: Dict[str, list] = {}
        for pdata in self.score_data.parts:
            if not self.part_vars.get(pdata.part_name, tk.BooleanVar(value=True)).get():
                continue
            result[pdata.part_name] = pdata.notes
        return result

    # ── Plot Updates ─────────────────────────────────────────────────────

    def _update_plot(self) -> None:
        self.ax.clear()
        self.ax.set_title("CC11 Timeline Preview")
        self.ax.set_xlabel("Beats (quarter notes)")
        self.ax.set_ylabel("CC11")
        self.ax.set_ylim(-2, 130)
        self.ax.grid(True, alpha=0.3)

        if self.score_data is None:
            self.ax.text(
                0.5, 0.5, "Import a MusicXML file to preview",
                ha="center", va="center", transform=self.ax.transAxes,
                fontsize=12, color="gray",
            )
            self.canvas.draw_idle()
            return

        timelines = self._compute_all_timelines()
        tpb = self.score_data.ticks_per_beat

        for i, (part_name, timeline) in enumerate(timelines.items()):
            if not timeline:
                continue
            beats = [t / tpb for t, _ in timeline]
            values = [v for _, v in timeline]
            color = PART_COLORS[i % len(PART_COLORS)]
            self.ax.plot(beats, values, color=color, linewidth=1.5,
                         label=part_name, alpha=0.85)

        # Draw dynamics reference lines
        dmap = self._get_dynamics_map()
        display_dyns = ["pp", "p", "mp", "mf", "f", "ff"]
        for dyn in display_dyns:
            if dyn in dmap:
                val = dmap[dyn]
                self.ax.axhline(y=val, color="gray", linestyle=":",
                                alpha=0.3, linewidth=0.8)
                self.ax.text(
                    self.ax.get_xlim()[1], val, f" {dyn}",
                    va="center", fontsize=8, color="gray", alpha=0.6,
                )

        if timelines:
            self.ax.legend(loc="upper left", fontsize=8, framealpha=0.7)

        self.fig.tight_layout()
        self.canvas.draw_idle()

    def _update_curve_preview(self) -> None:
        self.ax_curve.clear()
        curve = self._get_curve_type()

        ts = [i / 200 for i in range(201)]
        vs = [apply_curve(t, curve) for t in ts]

        self.ax_curve.plot(ts, vs, color="#2196F3", linewidth=2)
        self.ax_curve.plot([0, 1], [0, 1], color="gray", linestyle="--",
                           linewidth=0.8, alpha=0.5)
        self.ax_curve.set_xlim(0, 1)
        self.ax_curve.set_ylim(0, 1)
        self.ax_curve.set_xlabel("t", fontsize=9)
        self.ax_curve.set_ylabel("f(t)", fontsize=9)
        self.ax_curve.set_title(curve.value, fontsize=10)
        self.ax_curve.grid(True, alpha=0.2)
        self.fig_curve.tight_layout()
        self.canvas_curve.draw_idle()


def main() -> None:
    root = tk.Tk()
    DynamicsToCC11App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
