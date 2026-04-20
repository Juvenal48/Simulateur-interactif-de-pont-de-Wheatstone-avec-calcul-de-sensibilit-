#!/usr/bin/env python
# coding: utf-8

# In[1]:


import tkinter as tk
from tkinter import ttk
import numpy as np

# Calcul Vout
def compute_vout(Vcc, R1, R2, R3, R4):
    return Vcc * ((R2 / (R1 + R2)) - (R4 / (R3 + R4)))

# Mise à jour
def update(event=None):
    try:
        Vcc = float(vcc_entry.get())
        R0  = float(r0_entry.get())
        dR  = float(dr_entry.get())
    except ValueError:
        vout_label.config(text="Entrée invalide")
        gain_label.config(text="—")
        return

    mode = pont_type.get()

    # Types de pont
    if mode == "Quart":
        R1 = R0 + dR
        R2 = R3 = R4 = R0
    elif mode == "Demi":
        R1 = R0 + dR
        R2 = R0 - dR
        R3 = R4 = R0
    elif mode == "Complet":
        R1 = R0 + dR
        R2 = R0 - dR
        R3 = R0 - dR
        R4 = R0 + dR

    # Calcul Vout
    vout = compute_vout(Vcc, R1, R2, R3, R4)

    # Calcul gain (NumPy)
    dR_small = 0.01
    vout2 = compute_vout(Vcc, R1 + dR_small, R2, R3, R4)
    gain = (vout2 - vout) / (dR_small / R0)

    # Affichage
    vout_label.config(text=f"{vout:.6f} V")
    gain_label.config(text=f"{gain:.3f}")
    draw_bridge(R1, R2, R3, R4, vout)

# Dessin du pont
def draw_bridge(R1, R2, R3, R4, Vout):
    canvas.delete("all")

    top    = (200, 50)
    left   = (100, 150)
    right  = (300, 150)
    bottom = (200, 250)

    canvas.create_line(top, left)
    canvas.create_line(top, right)
    canvas.create_line(left, bottom)
    canvas.create_line(right, bottom)

    # Source (Vin)
    canvas.create_line(50, 50, 200, 50)
    canvas.create_line(50, 250, 200, 250)
    canvas.create_line(50, 50, 50, 250)
    canvas.create_oval(30, 120, 70, 180)
    canvas.create_text(50, 100, text="Vin")

    # Ligne Vout
    canvas.create_line(left[0], left[1], right[0], right[1], dash=(4, 2))
    canvas.create_text(200, 140, text=f"Vout={Vout:.4f}V", fill="blue")

    # Résistances (texte)
    canvas.create_text(150, 90,  text=f"R1={R1:.1f}Ω")
    canvas.create_text(260, 90,  text=f"R2={R2:.1f}Ω")
    canvas.create_text(150, 210, text=f"R3={R3:.1f}Ω")
    canvas.create_text(260, 210, text=f"R4={R4:.1f}Ω")

# Interface
root = tk.Tk()
root.title("Simulateur Pont de Wheatstone")

frame = ttk.Frame(root, padding=10)
frame.grid(row=0, column=0, sticky="n")

# Champs de saisie 
ttk.Label(frame, text="Vcc (V)").grid(row=0, column=0, sticky="w", pady=4)
vcc_entry = ttk.Entry(frame, width=12)
vcc_entry.insert(0, "5")
vcc_entry.grid(row=0, column=1, pady=4)

ttk.Label(frame, text="R0 (Ω)").grid(row=1, column=0, sticky="w", pady=4)
r0_entry = ttk.Entry(frame, width=12)
r0_entry.insert(0, "120")
r0_entry.grid(row=1, column=1, pady=4)

ttk.Label(frame, text="ΔR (Ω)").grid(row=2, column=0, sticky="w", pady=4)
dr_entry = ttk.Entry(frame, width=12)
dr_entry.insert(0, "1")
dr_entry.grid(row=2, column=1, pady=4)

# Type de pont
ttk.Label(frame, text="Type de pont").grid(row=3, column=0, sticky="w", pady=4)
pont_type = ttk.Combobox(frame, values=["Quart", "Demi", "Complet"], width=10)
pont_type.current(0)
pont_type.grid(row=3, column=1, pady=4)

# Bouton Calculer 
calc_btn = ttk.Button(frame, text="Calculer", command=update)
calc_btn.grid(row=4, column=0, columnspan=2, pady=10)

# Appui sur Entrée depuis n'importe quel champ
for entry in (vcc_entry, r0_entry, dr_entry):
    entry.bind("<Return>", update)

# Résultats 
ttk.Label(frame, text="Vout").grid(row=5, column=0, sticky="w", pady=4)
vout_label = ttk.Label(frame, text="—")
vout_label.grid(row=5, column=1, pady=4)

ttk.Label(frame, text="Gain (sensibilité)").grid(row=6, column=0, sticky="w", pady=4)
gain_label = ttk.Label(frame, text="—")
gain_label.grid(row=6, column=1, pady=4)

# Canvas (schéma) 
canvas = tk.Canvas(root, width=400, height=300, bg="white")
canvas.grid(row=0, column=1, padx=10, pady=10)

root.mainloop()


# In[4]:





# In[5]:





# In[4]:





# In[ ]:




