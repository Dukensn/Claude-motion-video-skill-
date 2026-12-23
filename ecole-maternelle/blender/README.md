# Maquette Blender

Sources de la maquette, des photos, des plans et de la visite 3D (deux versions : `etage` et `plain`).

1. `pip install bpy pillow numpy scipy`, puis `python get.py` (modèles et textures CC0 de Poly Haven), `python tex.py`, `python sol.py`.
2. `VERS=etage python main.py` construit `etage.blend` (ou `VERS=plain`).
3. `VERS=etage python vues.py 24 1.4 pl0 ext ec0` calcule les photos. `planlab.py` et `lab.py` ajoutent les noms et les cotes.
4. Visite 3D : `vegweb.py`, `bake2.py 6`, `lisse.py etage`, `pack.py etage ../public/visite`.

Dimensions : terrain 30 × 22 m, classes 7,00 × 7,33 m, voir `bat.py`.
