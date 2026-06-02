#! /usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk


class Toplevel1:
    def __init__(self, top=None, data=None):

        self.top = top

        top.geometry("400x300")
        top.title("Product List")

        self.frame = tk.LabelFrame(top, text="Product")
        self.frame.pack(fill="both", expand=True, padx=10, pady=10)

        if data:
            for i, item in enumerate(data):
                text = f" - ID: {item[0]}  - Name: {item[1]} - Qty: {item[2]}  - Price: {item[3]}"
                tk.Label(self.frame, text=text, anchor="w").grid(row=i, column=0, sticky="w", padx=10, pady=5)
        else:
            tk.Label(self.frame, text="No data available").pack()
