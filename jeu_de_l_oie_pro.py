import tkinter as tk
from tkinter import messagebox, simpledialog
import random
import time
import os
import ctypes
import threading
import subprocess

# ------------------------------------------------------------
# GESTION DE LA MUSIQUE - VERSION ULTRA ROBBUSTE
# ------------------------------------------------------------
MUSIC_ACTIVE = False

def arreter_toute_musique():
    """Arrête TOUTE la musique - méthode radicale"""
    try:
        winmm = ctypes.WinDLL('winmm.dll')
        winmm.mciSendStringW('stop musique', None, 0, None)
        winmm.mciSendStringW('close musique', None, 0, None)
    except:
        pass
    try:
        import pygame
        pygame.mixer.music.stop()
        pygame.mixer.stop()
    except:
        pass
    print("🔇 Musique arrêtée")

def jouer_musique_winmm(fichier, boucle=False):
    """Joue un MP3 avec winmm.dll - méthode Windows native"""
    if not os.path.exists(fichier):
        print(f"❌ Fichier introuvable: {fichier}")
        return False
    
    try:
        winmm = ctypes.WinDLL('winmm.dll')
        fichier_abs = os.path.abspath(fichier)
        
        # Arrêter l'ancienne
        winmm.mciSendStringW('stop musique', None, 0, None)
        winmm.mciSendStringW('close musique', None, 0, None)
        
        # Ouvrir le fichier
        cmd = f'open "{fichier_abs}" type mpegvideo alias musique'
        winmm.mciSendStringW(cmd, None, 0, None)
        
        if boucle:
            winmm.mciSendStringW('play musique repeat', None, 0, None)
            print(f"✅ Musique en boucle: {os.path.basename(fichier)}")
        else:
            winmm.mciSendStringW('play musique', None, 0, None)
            print(f"✅ Musique jouée: {os.path.basename(fichier)}")
        
        return True
    except Exception as e:
        print(f"❌ Erreur winmm: {e}")
        return False

def jouer_musique_avec_vlc(fichier):
    """Tente de jouer avec VLC si installé"""
    try:
        # Vérifier si VLC est installé
        vlc_paths = [
            r"C:\Program Files\VideoLAN\VLC\vlc.exe",
            r"C:\Program Files (x86)\VideoLAN\VLC\vlc.exe"
        ]
        vlc_path = None
        for p in vlc_paths:
            if os.path.exists(p):
                vlc_path = p
                break
        
        if vlc_path:
            # Jouer en boucle
            subprocess.Popen([vlc_path, "--loop", "--play-and-exit", fichier], 
                           shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"✅ Musique lancée avec VLC: {os.path.basename(fichier)}")
            return True
    except:
        pass
    return False

def jouer_musique_wmp(fichier, boucle=False):
    """Joue avec Windows Media Player (via win32com)"""
    try:
        import win32com.client
        wmp = win32com.client.Dispatch("WMPlayer.OCX")
        
        if boucle:
            playlist = wmp.newPlaylist("victoire", "")
            media = wmp.newMedia(fichier)
            playlist.appendItem(media)
            wmp.currentPlaylist = playlist
            wmp.controls.play()
            wmp.settings.setMode("loop", True)
        else:
            wmp.URL = fichier
            wmp.controls.play()
        
        print(f"✅ Musique jouée avec WMP: {os.path.basename(fichier)}")
        return True
    except Exception as e:
        print(f"❌ Erreur WMP: {e}")
        return False

def jouer_musique_pygame(fichier, boucle=False):
    """Joue avec pygame si disponible"""
    try:
        import pygame
        pygame.mixer.init()
        if boucle:
            pygame.mixer.music.load(fichier)
            pygame.mixer.music.play(-1)
        else:
            son = pygame.mixer.Sound(fichier)
            son.play()
        print(f"✅ Musique jouée avec pygame: {os.path.basename(fichier)}")
        return True
    except:
        return False

def jouer_musique_finale(fichier, boucle=True):
    """Joue un MP3 en essayant TOUTES les méthodes possibles"""
    if not os.path.exists(fichier):
        print(f"❌ Fichier introuvable: {fichier}")
        return False
    
    print(f"🎵 Tentative de lecture: {os.path.basename(fichier)}")
    
    # 1. winmm (API Windows)
    if jouer_musique_winmm(fichier, boucle):
        return True
    
    # 2. WMP (COM)
    if jouer_musique_wmp(fichier, boucle):
        return True
    
    # 3. VLC (si installé)
    if jouer_musique_avec_vlc(fichier):
        return True
    
    # 4. pygame
    if jouer_musique_pygame(fichier, boucle):
        return True
    
    print(f"❌ Échec de toutes les méthodes pour: {os.path.basename(fichier)}")
    return False

def jouer_musique_ambiance():
    """Joue la musique d'ambiance en boucle"""
    if os.path.exists(CHEMIN_AMBIANCE):
        return jouer_musique_finale(CHEMIN_AMBIANCE, boucle=True)
    else:
        print(f"❌ Fichier d'ambiance introuvable: {CHEMIN_AMBIANCE}")
        return False

def jouer_musique_victoire():
    """Joue la musique de victoire - METHODE ULTRA ROBBUSTE"""
    print("🏆 VICTOIRE ! Lancement de la musique de victoire...")
    
    # 1. Arrêter toute musique
    arreter_toute_musique()
    time.sleep(0.5)
    
    # 2. Vérifier le fichier
    if not os.path.exists(CHEMIN_VICTOIRE):
        print(f"❌ Fichier de victoire introuvable: {CHEMIN_VICTOIRE}")
        return False
    
    # 3. TENTER TOUTES LES MÉTHODES EN PARALLÈLE
    resultat = False
    
    # Méthode 1: winmm (API Windows)
    if jouer_musique_winmm(CHEMIN_VICTOIRE, boucle=True):
        resultat = True
    
    # Méthode 2: WMP
    if jouer_musique_wmp(CHEMIN_VICTOIRE, boucle=True):
        resultat = True
    
    # Méthode 3: VLC (si installé)
    if jouer_musique_avec_vlc(CHEMIN_VICTOIRE):
        resultat = True
    
    # Méthode 4: pygame
    if jouer_musique_pygame(CHEMIN_VICTOIRE, boucle=True):
        resultat = True
    
    if resultat:
        print("🎵 Musique de victoire lancée ! (au moins une méthode a fonctionné)")
    else:
        print("❌ Aucune méthode n'a fonctionné pour la musique de victoire")
        print("💡 Essayez d'installer: pip install pygame")
        print("💡 Ou vérifiez que VLC est installé")
    
    return resultat

def arreter_musique():
    """Arrête toute la musique"""
    arreter_toute_musique()

# ------------------------------------------------------------
# CONSTANTES DU JEU
# ------------------------------------------------------------
NB_CASES = 63
GOOSE_SQUARES = {5, 9, 14, 18, 23, 27, 32, 36, 41, 45, 50, 54, 59}
SPECIAL_SQUARES = {6: 12, 42: 30, 58: 0}
SKIP_SQUARES = {19: 1, 31: 2, 52: 1}
PLAYER_COLORS = ["#E74C3C", "#3498DB", "#2ECC71", "#F1C40F"]
PLAYER_NAMES = ["Joueur 1", "Joueur 2", "Joueur 3", "Joueur 4"]

COLOR_BG = "#1E2A3A"
COLOR_ACCENT = "#F39C12"

# --- CONFIGUREZ VOS CHEMINS ICI ---
CHEMIN_AMBIANCE = r"C:\Users\PC\Desktop\StudyLove\stage\Game\ambiance.mp3"
CHEMIN_VICTOIRE = r"C:\Users\PC\Desktop\StudyLove\stage\Game\fond.mp3"
# ----------------------------------

# ------------------------------------------------------------
# MODÈLE - (identique)
# ------------------------------------------------------------
class Player:
    def __init__(self, idx, name, color):
        self.idx = idx
        self.name = name
        self.color = color
        self.pos = 0
        self.skip_turns = 0

class Game:
    def __init__(self, num_players=2):
        self.players = [Player(i, PLAYER_NAMES[i], PLAYER_COLORS[i]) for i in range(num_players)]
        self.current_player_idx = 0
        self.double_count = 0
        self.extra_turn = False
        self.winner = None

    def get_current_player(self):
        return self.players[self.current_player_idx]

    def next_turn(self):
        if self.winner is not None:
            return
        if self.extra_turn:
            self.extra_turn = False
            return
        for _ in range(len(self.players)):
            self.current_player_idx = (self.current_player_idx + 1) % len(self.players)
            p = self.get_current_player()
            if p.skip_turns > 0:
                p.skip_turns -= 1
                continue
            break

    def roll_dice(self):
        return random.randint(1, 6), random.randint(1, 6)

    def move_player(self, player_idx, steps):
        player = self.players[player_idx]
        new_pos = player.pos + steps
        if new_pos > NB_CASES:
            new_pos = NB_CASES - (new_pos - NB_CASES)
        if new_pos < 0:
            new_pos = 0
        player.pos = new_pos

        if player.pos == NB_CASES:
            self.winner = player
            return True

        if player.pos in GOOSE_SQUARES:
            return self.move_player(player_idx, steps)

        if player.pos in SPECIAL_SQUARES:
            player.pos = SPECIAL_SQUARES[player.pos]
            if player.pos in GOOSE_SQUARES:
                return self.move_player(player_idx, steps)

        if player.pos in SKIP_SQUARES:
            player.skip_turns = SKIP_SQUARES[player.pos]

        return False

# ------------------------------------------------------------
# ÉCRAN D'ACCUEIL
# ------------------------------------------------------------
class HomeScreen(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=COLOR_BG)
        self.app = app
        self.pack(fill=tk.BOTH, expand=True)

        print("🎵 Lancement de la musique d'ambiance...")
        jouer_musique_ambiance()

        center = tk.Frame(self, bg=COLOR_BG)
        center.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(center, text="🦢 JEU DE L'OIE", font=("Arial", 40, "bold"),
                 bg=COLOR_BG, fg=COLOR_ACCENT).pack(pady=20)
        tk.Label(center, text="Le grand classique revisité", font=("Arial", 16),
                 bg=COLOR_BG, fg="white").pack(pady=10)

        btn_style = {"font": ("Arial", 14, "bold"), "bg": COLOR_ACCENT, "fg": "#1E2A3A",
                     "activebackground": "#E67E22", "activeforeground": "white",
                     "relief": tk.RAISED, "bd": 3, "width": 18, "pady": 10}

        tk.Button(center, text="🎲 Nouvelle partie", command=self.start_game, **btn_style).pack(pady=8)
        tk.Button(center, text="📖 Règles", command=self.show_rules, **btn_style).pack(pady=8)
        tk.Button(center, text="❌ Quitter", command=self.quit_app, **btn_style).pack(pady=8)

    def start_game(self):
        num = 2
        try:
            resp = simpledialog.askinteger("Nouvelle partie", "Nombre de joueurs (2-4) :",
                                           parent=self, minvalue=2, maxvalue=4)
            if resp is not None:
                num = resp
        except:
            pass
        self.app.launch_game(num)

    def show_rules(self):
        rules_text = (
            "🦢 RÈGLES DU JEU DE L'OIE\n\n"
            "• Chaque joueur lance deux dés à son tour.\n"
            "• Arrivée exacte exigée (rebond si dépasse).\n"
            "• Cases Oie : Avancez à nouveau du même nombre de pas.\n"
            "• Cases spéciales :\n"
            "  🌉 6 (Pont) → 12\n"
            "  🏨 19 (Auberge) → sauter 1 tour\n"
            "  ⛲ 31 (Puits) → sauter 2 tours\n"
            "  🌀 42 (Labyrinthe) → 30\n"
            "  ⛓️ 52 (Prison) → sauter 1 tour\n"
            "  💀 58 (Mort) → retour au départ\n"
            "• Double : rejouer. 3 doubles consécutifs → retour au départ.\n"
            "• Le premier arrivé case 63 gagne !"
        )
        messagebox.showinfo("Règles", rules_text)

    def quit_app(self):
        arreter_musique()
        self.app.quit()

# ------------------------------------------------------------
# PLATEAU DE JEU - (très légèrement modifié pour la victoire)
# ------------------------------------------------------------
class GameBoard(tk.Frame):
    def __init__(self, master, app, num_players):
        super().__init__(master, bg=COLOR_BG)
        self.app = app
        self.master = master
        self.game = Game(num_players)
        self.animating = False
        self.player_items = []
        self.victoire_jouee = False

        self.pack(fill=tk.BOTH, expand=True)

        left_frame = tk.Frame(self, bg=COLOR_BG)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        right_frame = tk.Frame(self, bg=COLOR_BG, width=280)
        right_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)
        right_frame.pack_propagate(False)

        self.canvas = tk.Canvas(left_frame, width=780, height=580, bg="#ECF0F1", highlightthickness=0)
        self.canvas.pack()

        tk.Label(right_frame, text="🎯 Partie en cours", font=("Arial", 16, "bold"),
                 bg=COLOR_BG, fg=COLOR_ACCENT).pack(pady=(0, 15))

        self.dice_canvas = tk.Canvas(right_frame, width=140, height=70, bg=COLOR_BG, highlightthickness=0)
        self.dice_canvas.pack(pady=10)

        self.turn_label = tk.Label(right_frame, text="Tour : Joueur 1", font=("Arial", 14, "bold"),
                                   bg=COLOR_BG, fg="white")
        self.turn_label.pack(pady=10)

        self.status_label = tk.Label(right_frame, text="Cliquez sur 'Lancer'", font=("Arial", 11),
                                     bg=COLOR_BG, fg="#BDC3C7", wraplength=240, justify="center")
        self.status_label.pack(pady=5)

        btn_frame = tk.Frame(right_frame, bg=COLOR_BG)
        btn_frame.pack(pady=20)

        self.roll_btn = tk.Button(btn_frame, text="🎲 Lancer", font=("Arial", 12, "bold"),
                                  bg="#3498DB", fg="white", padx=20, pady=8,
                                  command=self.roll_dice)
        self.roll_btn.grid(row=0, column=0, padx=5)

        self.back_btn = tk.Button(btn_frame, text="🏠 Accueil", font=("Arial", 12, "bold"),
                                  bg="#E67E22", fg="white", padx=20, pady=8,
                                  command=self.go_home)
        self.back_btn.grid(row=0, column=1, padx=5)

        self.draw_legend(right_frame)
        self.draw_board()
        self.update_ui()
        self.update_dice(1, 1)

    def draw_board(self):
        self.canvas.delete("all")
        cols, rows = 9, 7
        cell_w, cell_h = 75, 75
        padding = 25

        for i in range(NB_CASES + 1):
            row = i // cols
            col = i % cols
            if row % 2 == 1:
                col = cols - 1 - col
            x0 = padding + col * cell_w
            y0 = padding + (rows - 1 - row) * cell_h
            x1 = x0 + cell_w
            y1 = y0 + cell_h

            if i == 0:
                color = "#D5D8DC"
            elif i == NB_CASES:
                color = "#F1C40F"
            elif i in GOOSE_SQUARES:
                color = "#A9DFBF"
            elif i in SPECIAL_SQUARES:
                color = "#AED6F1" if i == 6 else "#D7BDE2" if i == 42 else "#F5B7B1"
            elif i in SKIP_SQUARES:
                color = "#F9E79F" if i == 19 else "#AEB6BF" if i == 31 else "#F1948A"
            else:
                color = "#FDFEFE" if (i % 2 == 0) else "#F4F6F7"

            self.canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="#BDC3C7", width=1)
            txt = "Départ" if i == 0 else str(i)
            self.canvas.create_text((x0 + x1)//2, (y0 + y1)//2, text=txt,
                                    font=("Arial", 8, "bold"), fill="#2C3E50")

        icons = {6: "🌉", 19: "🏨", 31: "⛲", 42: "🌀", 52: "⛓️", 58: "💀"}
        for case, icon in icons.items():
            r, c = self._grid_coords(case)
            x = padding + c * cell_w + cell_w//2
            y = padding + (rows - 1 - r) * cell_h + cell_h//2 - 15
            self.canvas.create_text(x, y, text=icon, font=("Arial", 16))

        self.cell_centers = {}
        for i in range(NB_CASES + 1):
            r, c = self._grid_coords(i)
            x = padding + c * cell_w + cell_w//2
            y = padding + (rows - 1 - r) * cell_h + cell_h//2
            self.cell_centers[i] = (x, y)

        self.player_items = []

    def _grid_coords(self, case):
        cols = 9
        row = case // cols
        col = case % cols
        if row % 2 == 1:
            col = cols - 1 - col
        return row, col

    def update_ui(self):
        for item in self.player_items:
            self.canvas.delete(item)
        self.player_items.clear()

        offsets = [(-15,-15), (15,-15), (-15,15), (15,15)]
        for idx, player in enumerate(self.game.players):
            if player.pos not in self.cell_centers:
                continue
            cx, cy = self.cell_centers[player.pos]
            ox, oy = offsets[idx % len(offsets)]
            r = 14
            
            shadow = self.canvas.create_oval(cx+ox-r+2, cy+oy-r+2, cx+ox+r+2, cy+oy+r+2,
                                             fill="gray", outline="gray", width=1)
            self.player_items.append(shadow)
            
            item = self.canvas.create_oval(cx+ox-r, cy+oy-r, cx+ox+r, cy+oy+r,
                                           fill=player.color, outline="white", width=2)
            self.player_items.append(item)
            
            text = self.canvas.create_text(cx+ox, cy+oy, text=player.name[0],
                                          font=("Arial", 10, "bold"), fill="white")
            self.player_items.append(text)

        cur = self.game.get_current_player()
        self.turn_label.config(text=f"Tour : {cur.name}", fg=cur.color)
        if self.game.winner:
            self.status_label.config(text=f"🏆 {self.game.winner.name} a gagné !", fg="#F1C40F")
            self.roll_btn.config(state=tk.DISABLED)
            
            if not self.victoire_jouee:
                self.victoire_jouee = True
                print("🏆 Victoire détectée !")
                jouer_musique_victoire()
        else:
            self.roll_btn.config(state=tk.NORMAL)

    def update_dice(self, d1, d2):
        self.dice_canvas.delete("all")
        self._draw_die(0, 0, 60, d1)
        self._draw_die(80, 0, 60, d2)

    def _draw_die(self, x, y, size, value):
        self.dice_canvas.create_rectangle(x, y, x+size, y+size,
                                          fill="white", outline="#2C3E50", width=2)
        dot_pos = {
            1: [(0.5,0.5)],
            2: [(0.3,0.3), (0.7,0.7)],
            3: [(0.3,0.3), (0.5,0.5), (0.7,0.7)],
            4: [(0.3,0.3), (0.7,0.3), (0.3,0.7), (0.7,0.7)],
            5: [(0.3,0.3), (0.7,0.3), (0.5,0.5), (0.3,0.7), (0.7,0.7)],
            6: [(0.3,0.2), (0.7,0.2), (0.3,0.5), (0.7,0.5), (0.3,0.8), (0.7,0.8)]
        }
        radius = size // 12
        for px, py in dot_pos.get(value, []):
            cx = x + px*size
            cy = y + py*size
            self.dice_canvas.create_oval(cx-radius, cy-radius, cx+radius, cy+radius,
                                         fill="#2C3E50")

    def draw_legend(self, parent):
        legend_frame = tk.Frame(parent, bg=COLOR_BG)
        legend_frame.pack(pady=15, fill=tk.X)
        tk.Label(legend_frame, text="Légende", font=("Arial", 12, "bold"),
                 bg=COLOR_BG, fg="white").pack(anchor="w")
        items = [
            ("#27AE60", "🦢 Oie"),
            ("#2980B9", "🌉 Pont (6→12)"),
            ("#F39C12", "🏨 Auberge (saut 1)"),
            ("#8E44AD", "⛲ Puits (saut 2)"),
            ("#E67E22", "🌀 Labyrinthe (→30)"),
            ("#C0392B", "⛓️ Prison (saut 1)"),
            ("#2C3E50", "💀 Mort (→0)"),
            ("#F1C40F", "🏆 Arrivée (63)")
        ]
        for color, label in items:
            f = tk.Frame(legend_frame, bg=COLOR_BG)
            f.pack(anchor="w", pady=1)
            tk.Canvas(f, width=18, height=18, bg=color, highlightthickness=0).pack(side=tk.LEFT)
            tk.Label(f, text=label, bg=COLOR_BG, fg="white", font=("Arial", 9)).pack(side=tk.LEFT, padx=5)

    def roll_dice(self):
        if self.animating or self.game.winner:
            return
        self.animating = True
        self.roll_btn.config(state=tk.DISABLED)
        self.back_btn.config(state=tk.DISABLED)

        def animate(count=0):
            if count < 8:
                d1, d2 = random.randint(1,6), random.randint(1,6)
                self.update_dice(d1, d2)
                self.master.after(100, lambda: animate(count+1))
            else:
                d1, d2 = self.game.roll_dice()
                self.update_dice(d1, d2)
                self._process_roll(d1, d2)
        animate()

    def _process_roll(self, d1, d2):
        player = self.game.get_current_player()
        steps = d1 + d2

        if d1 == d2:
            self.game.double_count += 1
            self.game.extra_turn = True
            if self.game.double_count >= 3:
                player.pos = 0
                self.game.double_count = 0
                self.game.extra_turn = False
                self.status_label.config(text="❌ 3 doubles consécutifs ! Retour au départ.", fg="#E74C3C")
                self.update_ui()
                self.game.next_turn()
                self.update_ui()
                self.animating = False
                self.roll_btn.config(state=tk.NORMAL)
                self.back_btn.config(state=tk.NORMAL)
                return
        else:
            self.game.double_count = 0
            self.game.extra_turn = False

        self.status_label.config(text=f"{player.name} lance {d1}+{d2} = {steps}", fg="white")
        self.master.update()

        self.animate_movement(player, steps)

    def animate_movement(self, player, steps):
        def move_one_step(current_step):
            if current_step > steps:
                self.finish_turn(player, steps)
                return
            
            new_pos = player.pos + 1
            if new_pos > NB_CASES:
                new_pos = NB_CASES - (new_pos - NB_CASES)
            player.pos = new_pos
            
            self.update_ui()
            self.master.update()
            
            delay = 150 if current_step < steps else 100
            self.master.after(delay, lambda: move_one_step(current_step + 1))
        
        move_one_step(1)

    def finish_turn(self, player, steps):
        pos = player.pos
        
        if pos == NB_CASES:
            self.game.winner = player
            self.status_label.config(text=f"🏆 {player.name} a gagné !", fg="#F1C40F")
            self.update_ui()
            
            messagebox.showinfo("Victoire !", f"🎉 Félicitations {player.name} !\nVous avez gagné la partie !")
            
            self.animating = False
            self.roll_btn.config(state=tk.DISABLED)
            self.back_btn.config(state=tk.NORMAL)
            return
        
        if pos in GOOSE_SQUARES:
            self.status_label.config(text=f"🦢 Oie ! {player.name} avance encore de {steps} pas !", fg="#27AE60")
            self.update_ui()
            self.master.update()
            self.master.after(500, lambda: self.animate_movement(player, steps))
            return
        
        if pos in SPECIAL_SQUARES:
            target = SPECIAL_SQUARES[pos]
            if pos == 6:
                msg = "🌉 Pont magique ! Téléportation vers la case 12 !"
            elif pos == 42:
                msg = "🌀 Labyrinthe ! Retour à la case 30 !"
            elif pos == 58:
                msg = "💀 Case Mort ! Retour au départ !"
            self.status_label.config(text=msg, fg="#8E44AD")
            player.pos = target
            self.update_ui()
            self.master.update()
            if target in GOOSE_SQUARES:
                self.master.after(500, lambda: self.animate_movement(player, steps))
                return
        
        if pos in SKIP_SQUARES:
            turns = SKIP_SQUARES[pos]
            msg = f"⏳ {player.name} saute {turns} tour(s) !" if turns == 1 else f"⏳ {player.name} saute {turns} tours !"
            self.status_label.config(text=msg, fg="#E67E22")
            player.skip_turns = turns
            self.update_ui()
        
        self.master.after(500, lambda: self.next_turn())

    def next_turn(self):
        self.game.next_turn()
        self.update_ui()
        self.animating = False
        self.roll_btn.config(state=tk.NORMAL)
        self.back_btn.config(state=tk.NORMAL)

    def go_home(self):
        if self.animating:
            return
        arreter_musique()
        self.app.show_home()

# ------------------------------------------------------------
# APPLICATION PRINCIPALE
# ------------------------------------------------------------
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Jeu de l'Oie - Édition Prestige")
        self.geometry("1100x700")
        self.resizable(False, False)
        self.configure(bg=COLOR_BG)

        self.container = tk.Frame(self, bg=COLOR_BG)
        self.container.pack(fill=tk.BOTH, expand=True)

        self.current_frame = None
        self.show_home()

    def show_home(self):
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = HomeScreen(self.container, self)
        self.current_frame.pack(fill=tk.BOTH, expand=True)

    def launch_game(self, num_players):
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = GameBoard(self.container, self, num_players)
        self.current_frame.pack(fill=tk.BOTH, expand=True)

# ------------------------------------------------------------
# LANCEMENT
# ------------------------------------------------------------
if __name__ == "__main__":
    app = App()
    app.mainloop()