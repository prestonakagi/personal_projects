"""

What Changed for 2D Grids

• Dynamic Minimum Width (max(event.width, req_width)): Instead of forcing width=e.width, _on_canvas_configure compares the canvas width against the grid's requested width (winfo_reqwidth()). When your window is small, the grid stays at its full natural size so the horizontal scrollbar works. When you maximize the window, the grid stretches to fill the extra space.
• Column minsize and weight: Setting minsize on scrollable_frame.grid_columnconfigure() prevents columns from crushing together when the window narrows. Setting weight=1 lets those columns stretch evenly when the window expands.
• Horizontal Wheel Scrolling: Holding Shift while scrolling the mousewheel triggers xview_scroll to pan left and right smoothly.
"""

import tkinter as tk
from tkinter import ttk

class ScrollableGridFrame(ttk.Frame):
    def __init__(self, container, *args, **kwargs):
        super().__init__(container, *args, **kwargs)
        
        # Configure grid weights so the canvas expands with the container
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # 1. Create Canvas and both Scrollbars
        self.canvas = tk.Canvas(self, highlightthickness=0)
        v_scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        h_scrollbar = ttk.Scrollbar(self, orient="horizontal", command=self.canvas.xview)

        self.canvas.configure(
            yscrollcommand=v_scrollbar.set,
            xscrollcommand=h_scrollbar.set
        )

        # 2. Place Canvas and Scrollbars using grid
        self.canvas.grid(row=0, column=0, sticky="nsew")
        v_scrollbar.grid(row=0, column=1, sticky="ns")
        h_scrollbar.grid(row=1, column=0, sticky="ew")

        # 3. Create the inner frame for your grid widgets
        self.scrollable_frame = ttk.Frame(self.canvas)

        # 4. Update scrollregion whenever the grid grows or shrinks
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        # 5. Place inner frame in canvas WITHOUT locking its width
        self.canvas_window = self.canvas.create_window(
            (0, 0), window=self.scrollable_frame, anchor="nw"
        )

        # Optional: Stretch grid to fill canvas ONLY if canvas is wider than the grid
        self.canvas.bind("<Configure>", self._on_canvas_configure)

        # 6. Enable vertical and horizontal mousewheel scrolling
        self.scrollable_frame.bind("<Enter>", self._bind_mousewheel)
        self.scrollable_frame.bind("<Leave>", self._unbind_mousewheel)

    def _on_canvas_configure(self, event):
        # Allow the inner frame to be at least as wide as the canvas,
        # while still letting it grow wider if grid columns require it.
        req_width = self.scrollable_frame.winfo_reqwidth()
        new_width = max(event.width, req_width)
        self.canvas.itemconfig(self.canvas_window, width=new_width)

    def _bind_mousewheel(self, event):
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind_all("<Shift-MouseWheel>", self._on_shift_mousewheel)
        # Linux support
        self.canvas.bind_all("<Button-4>", self._on_mousewheel)
        self.canvas.bind_all("<Button-5>", self._on_mousewheel)

    def _unbind_mousewheel(self, event):
        self.canvas.unbind_all("<MouseWheel>")
        self.canvas.unbind_all("<Shift-MouseWheel>")
        self.canvas.unbind_all("<Button-4>")
        self.canvas.unbind_all("<Button-5>")

    def _on_mousewheel(self, event):
        if event.num == 4 or event.delta > 0:
            self.canvas.yview_scroll(-1, "units")
        elif event.num == 5 or event.delta < 0:
            self.canvas.yview_scroll(1, "units")

    def _on_shift_mousewheel(self, event):
        if event.delta > 0:
            self.canvas.xview_scroll(-1, "units")
        elif event.delta < 0:
            self.canvas.xview_scroll(1, "units")


# --- Example Usage with a Wide Grid ---
if __name__ == "__main__":
    root = tk.Tk()
    root.title("2D Scrollable Grid Example")
    root.geometry("500x350")

    grid_container = ScrollableGridFrame(root)
    grid_container.pack(fill="both", expand=True, padx=10, pady=10)

    # Configure inner grid columns to expand evenly when window is wide
    num_cols = 12
    for col in range(num_cols):
        grid_container.scrollable_frame.grid_columnconfigure(col, weight=1, minsize=90)

    # Populate a 25x12 grid inside scrollable_frame
    for r in range(25):
        for c in range(num_cols):
            lbl = ttk.Label(
                grid_container.scrollable_frame,
                text=f"R{r+1} C{c+1}",
                borderwidth=1,
                relief="solid",
                padding=6,
                anchor="center"
            )
            lbl.grid(row=r, column=c, sticky="nsew", padx=1, pady=1)

    root.mainloop()
