import tkinter as tk
from tkinter import ttk
from tkcalendar import DateEntry
from datetime import date
class Application(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Gestion des Consultations Médicales")
        self.geometry("1080x720")
        self.state('zoomed')  # Maximiser la fenêtre au démarrage
        self.configure(bg="#2E2E2E")  # Arrière-plan général en gris foncé
        self._creer_barre_menu()
        
        # Styles globaux
        self.style = ttk.Style()
        self.style.theme_use("clam")  # Utiliser le thème 'clam' comme base

        # Configuration du thème Sombre Élégant
        self.style.configure("TButton", font=("Arial", 12), padding=5, background="#607D8B", foreground="#ffffff")
        self.style.map("TButton", background=[("active", "#03A9F4")])  # Changement de couleur au survol
        self.style.configure("TLabel", font=("Arial", 12), background="#2E2E2E", foreground="#eeeeee")
        self.style.configure("Treeview", font=("Arial", 10), background="#424242", fieldbackground="#424242", foreground="#eeeeee")
        self.style.configure("Treeview.Heading", font=("Arial", 12, "bold"), background="#4CAF50", foreground="#ffffff")
        self.style.map("Treeview", background=[("selected", "#03A9F4")])  # Couleur de sélection

        # Titre de l'application
        self.titre = ttk.Label(
            self,
            text="Gestion des Consultations",
            font=("Arial", 20, "bold"),
            background="#2E2E2E",
            foreground="#03A9F4"  # Couleur du titre
        )
        self.titre.grid(row=0, column=0, columnspan=6, pady=(10, 20), sticky="n")  # Centré en haut

        # Configuration de la grille pour la réactivité
        for i in range(6):  # 6 colonnes
            self.grid_columnconfigure(i, weight=1, uniform="equal")
        for i in range(8):  # 8 lignes
            self.grid_rowconfigure(i, weight=1)

        # Ligne 1 : Rechercher une consultation
        self.label_recherche = ttk.Label(self, text="Rechercher par Nom")
        self.label_recherche.grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.entry_recherche = ttk.Entry(self)
        self.entry_recherche.grid(row=1, column=1, padx=10, pady=5, sticky="ew")

        self.btn_rechercher = ttk.Button(self, text="Rechercher", command=self.rechercher)
        self.btn_rechercher.grid(row=1, column=2, padx=10, pady=5)

        # Ligne 2 : Nom et Prénom
        self.label_nom = ttk.Label(self, text="Nom *")
        self.label_nom.grid(row=2, column=0, padx=10, pady=5, sticky="w")
        self.entry_nom = ttk.Entry(self)
        self.entry_nom.grid(row=2, column=1, padx=10, pady=5, sticky="ew")

        self.label_prenom = ttk.Label(self, text="Prénom *")
        self.label_prenom.grid(row=2, column=2, padx=10, pady=5, sticky="w")
        self.entry_prenom = ttk.Entry(self)
        self.entry_prenom.grid(row=2, column=3, padx=10, pady=5, sticky="ew")

        # Ligne 3 : Âge, Civilité et Date de Consultation
        self.label_age = ttk.Label(self, text="Âge *")
        self.label_age.grid(row=3, column=0, padx=10, pady=5, sticky="w")
        self.entry_age = ttk.Entry(self)
        self.entry_age.grid(row=3, column=1, padx=10, pady=5, sticky="ew")

        self.label_civilite = ttk.Label(self, text="Civilité *")
        self.label_civilite.grid(row=3, column=2, padx=10, pady=5, sticky="w")
        self.combo_civilite = ttk.Combobox(self, values=["Homme", "Femme"], state="readonly")
        self.combo_civilite.grid(row=3, column=3, padx=10, pady=5, sticky="ew")

        # Calendrier
        self.label_date = ttk.Label(self, text="Date de Consultation")
        self.label_date.grid(row=3, column=4, padx=10, pady=5, sticky="w")
        self.entry_date = DateEntry(
            self,
            width=12,
            background="#424242",
            foreground="#eeeeee",
            borderwidth=2,
            date_pattern="yyyy-mm-dd",
            selectbackground="#03A9F4"
        )
        self.entry_date.grid(row=3, column=5, padx=10, pady=5, sticky="w")

        # Ligne 4 : Diagnostic et Traitement (multilignes)
        self.label_diagnostic = ttk.Label(self, text="Diagnostic *")
        self.label_diagnostic.grid(row=4, column=0, padx=10, pady=5, sticky="w")
        self.frame_diagnostic = tk.Frame(self, bg="#2E2E2E")
        self.frame_diagnostic.grid(row=4, column=1, columnspan=3, padx=10, pady=5, sticky="nsew")
        self.scroll_diagnostic = tk.Scrollbar(self.frame_diagnostic)
        self.scroll_diagnostic.pack(side="right", fill="y")
        self.entry_diagnostic = tk.Text(self.frame_diagnostic, wrap="word", height=5, yscrollcommand=self.scroll_diagnostic.set, bg="#424242", fg="#eeeeee")
        self.entry_diagnostic.pack(side="left", fill="both", expand=True)
        self.scroll_diagnostic.config(command=self.entry_diagnostic.yview)

        self.label_traitement = ttk.Label(self, text="Traitement *")
        self.label_traitement.grid(row=4, column=4, padx=10, pady=5, sticky="w")
        self.frame_traitement = tk.Frame(self, bg="#2E2E2E")
        self.frame_traitement.grid(row=4, column=5, columnspan=3, padx=10, pady=5, sticky="nsew")
        self.scroll_traitement = tk.Scrollbar(self.frame_traitement)
        self.scroll_traitement.pack(side="right", fill="y")
        self.entry_traitement = tk.Text(self.frame_traitement, wrap="word", height=5, yscrollcommand=self.scroll_traitement.set, bg="#424242", fg="#eeeeee")
        self.entry_traitement.pack(side="left", fill="both", expand=True)
        self.scroll_traitement.config(command=self.entry_traitement.yview)

        # Boutons Ajouter et Réinitialiser sur la même ligne
        self.btn_ajouter = ttk.Button(self, text="Ajouter", command=self.ajouter)
        self.btn_ajouter.grid(row=5, column=1, padx=10, pady=5)

        self.btn_reinitialiser = ttk.Button(self, text="Réinitialiser", command=self.reinitialiser)
        self.btn_reinitialiser.grid(row=5, column=2, padx=10, pady=5)

        # Bouton pour afficher les dernières consultations
        self.btn_derniere = ttk.Button(self, text="Historique", command=self.afficher_derniere)
        self.btn_derniere.grid(row=1, column=3, padx=10, pady=5)  # Ligne 6, colonne 1

        # Bouton pour quitter l'application
        self.btn_quitter = ttk.Button(self, text="Quitter")
        self.btn_quitter.grid(row=5, column=3, padx=10, pady=5)  # Ligne 6, colonne 2

        # Ajouter un cadre pour permettre le défilement
        self.frame_table = tk.Frame(self, bg="#2E2E2E")
        self.frame_table.grid(row=7, column=0, columnspan=6, padx=10, pady=10, sticky="nsew")

        # Configuration de la grille pour le conteneur du tableau
        self.frame_table.grid_rowconfigure(0, weight=1)
        self.frame_table.grid_columnconfigure(0, weight=1)

        # Ajouter une barre de défilement verticale pour le tableau
        self.scroll_y = tk.Scrollbar(self.frame_table, orient="vertical")
        self.scroll_y.grid(row=0, column=1, sticky="ns")

        # Tableau pour afficher les consultations
        self.table = ttk.Treeview(
            self.frame_table,
            columns=("ID", "Nom", "Prénom", "Âge", "Civilité", "Date", "Diagnostic", "Traitement"),
            show="headings",
            yscrollcommand=self.scroll_y.set,
        )
        self.table.heading("ID", text="ID")
        self.table.heading("Nom", text="Nom")
        self.table.heading("Prénom", text="Prénom")
        self.table.heading("Âge", text="Âge")
        self.table.heading("Civilité", text="Civilité")
        self.table.heading("Date", text="Date")
        self.table.heading("Diagnostic", text="Diagnostic")
        self.table.heading("Traitement", text="Traitement")

        # Configuration des colonnes pour qu'elles s'étirent
        self.table.column("ID", width=50, stretch=False)  # Largeur fixe pour l'ID
        self.table.column("Âge", width=50, stretch=False)  # Largeur fixe pour l'Âge
        self.table.column("Civilité", width=80, stretch=False)  # Largeur fixe pour la Civilité
        self.table.column("Date", width=100, stretch=False)  # Largeur fixe pour la Date
        self.table.column("Nom", stretch=True)  # Étirement pour le Nom
        self.table.column("Prénom", stretch=True)  # Étirement pour le Prénom
        self.table.column("Diagnostic", stretch=True)  # Étirement pour le Diagnostic
        self.table.column("Traitement", stretch=True)  # Étirement pour le Traitement

        # Placement du tableau dans la grille
        self.table.grid(row=0, column=0, sticky="nsew")

        # Attacher les barres de défilement au tableau
        self.scroll_y.config(command=self.table.yview)

        # Définir des couleurs alternées pour les lignes du tableau
        self.table.tag_configure("oddrow", background="#424242")
        self.table.tag_configure("evenrow", background="#616161")

    def _creer_barre_menu(self):
        """Crée la barre de menu avec l'option d'aide"""
        self.menu_bar = tk.Menu(self, bg="#424242", fg="#eeeeee", activebackground="#03A9F4")
    
        # Menu Aide
        menu_aide = tk.Menu(self.menu_bar, tearoff=0, bg="#424242", fg="#eeeeee")
        self.menu_bar.add_cascade(label="Aide", menu=menu_aide)
    
        # Exposer le menu aide pour le contrôleur
        self.menu_aide = menu_aide

        self.config(menu=self.menu_bar)

    def reinitialiser(self):
        """Réinitialise tous les champs du formulaire"""
        self.entry_nom.delete(0, tk.END)
        self.entry_prenom.delete(0, tk.END)
        self.entry_age.delete(0, tk.END)
        self.combo_civilite.set("")
        self.entry_date.set_date(date.today())  # Réinitialise la date à aujourd'hui
        self.entry_diagnostic.delete("1.0", tk.END)  # Efface le contenu du champ multiligne
        self.entry_traitement.delete("1.0", tk.END)  # Efface le contenu du champ multiligne
        self.entry_recherche.delete(0, tk.END)

    def ajouter(self):
        pass

    def rechercher(self):
        pass

    def afficher_derniere(self):
        pass


if __name__ == "__main__":
    app = Application()
    app.mainloop()