from model import ajouter_consultation, rechercher_consultations, derniere_consultations
from tkinter import messagebox
from datetime import datetime
import tkinter as tk
from tkinter import ttk


class Controller:
    def __init__(self, view):
        self.view = view
        self.view.btn_ajouter.config(command=self.ajouter)
        self.view.btn_rechercher.config(command=self.rechercher)
        self.view.btn_derniere.config(command=self.afficher_derniere)
        self.view.btn_quitter.config(command=self.quitter)
        self.view.menu_aide.add_command(label="Fonctionnement du logiciel", command=self.afficher_aide)

    def afficher_aide(self):
        """Affiche une fenêtre d'aide avec les explications du logiciel"""
        fenetre_aide = tk.Toplevel(self.view)
        fenetre_aide.title("Aide - Fonctionnement du Logiciel")
        fenetre_aide.geometry("800x600")
        fenetre_aide.configure(bg="#2E2E2E")

        # Texte explicatif
        texte_aide = """
        Bienvenue dans le logiciel de gestion des consultations médicales

        Fonctionnalités principales :

        1. Ajouter une consultation :
        - Remplir tous les champs du formulaire
        - Format date : AAAA-MM-JJ
        - Cliquer sur 'Ajouter'

        2. Rechercher des consultations :
        - Entrer un nom dans le champ recherche
        - Cliquer sur 'Rechercher'
        - Double-clic sur un résultat pour voir les détails

        3. Historique des consultations :
        - Cliquer sur 'Historique' pour voir les dernières entrées
        - Double-clic pour voir les détails complets

        4. Réinitialisation :
        - Cliquer sur 'Réinitialiser' pour vider tous les champs

        Pour toute assistance supplémentaire, visitez le lien suivant :
        """

        cadre_texte = tk.Frame(fenetre_aide, bg="#2E2E2E")
        cadre_texte.pack(padx=20, pady=20, fill="both", expand=True)

        label_aide = tk.Label(
            cadre_texte,
            text=texte_aide,
            justify="left",
            font=("Arial", 12),
            bg="#2E2E2E",
            fg="#eeeeee",
            wraplength=700
        )
        label_aide.pack(pady=10)

        # Lien cliquable
        def ouvrir_lien(event):
            import webbrowser
            webbrowser.open("https://www.google.com")

        lien_label = tk.Label(
            cadre_texte,
            text="https://www.google.com",
            font=("Arial", 12, "underline"),
            fg="#03A9F4",
            bg="#2E2E2E",
            cursor="hand2"
        )
        lien_label.pack(pady=5)
        lien_label.bind("<Button-1>", ouvrir_lien)

        # Bouton de fermeture
        btn_fermer = ttk.Button(
            fenetre_aide,
            text="Fermer",
            command=fenetre_aide.destroy,
            style="TButton"
        )
        btn_fermer.pack(pady=10)



    def ajouter(self):
        """Ajoute une nouvelle consultation à la base de données."""
        nom = self.view.entry_nom.get()
        prenom = self.view.entry_prenom.get()
        age = self.view.entry_age.get()
        civilite = self.view.combo_civilite.get()
        date = self.view.entry_date.get()
        diagnostic = self.view.entry_diagnostic.get("1.0", tk.END).strip()  # Récupère tout le texte
        traitement = self.view.entry_traitement.get("1.0", tk.END).strip()  # Récupère tout le texte

        # Vérification que tous les champs sont remplis
        if not (nom and prenom and age and civilite and date and diagnostic and traitement):
            messagebox.showwarning("Attention", "Veuillez remplir tous les champs.")
            return

        # Vérification que l'âge est un entier valide
        try:
            age = int(age)
            if age <= 0 or age >= 150:  # Nouvelle condition
                messagebox.showerror("Erreur", "L'âge doit être un entier entre 1 et 149 ans.")
                return
        except ValueError:
            messagebox.showerror("Erreur", "L'âge doit être un entier valide.")
            return

        # Vérification que la date est valide
        try:
            date_consultation = datetime.strptime(date, "%Y-%m-%d")
            if date_consultation > datetime.now():
                messagebox.showerror("Erreur", "La date de consultation ne peut pas être dans le futur.")
                return
        except ValueError:
            messagebox.showerror("Erreur", "Le format de la date est invalide. Utilisez le format YYYY-MM-DD.")
            return

        # Ajout de la consultation à la base de données
        success, message=ajouter_consultation((nom,prenom,age,civilite,date,diagnostic,traitement))
        if success :
            messagebox.showinfo("Succès", message)
            self.view.reinitialiser()  # Réinitialiser les champs après l'ajout
        else:
            messagebox.showerror("Erreur", message)

    def rechercher(self):
        """Recherche des consultations par nom."""
        nom = self.view.entry_recherche.get()
        resultats, error = rechercher_consultations(nom)
        if error:
            messagebox.showerror("Erreur", error)
            return
        #effacer les anciens résultats
        for item in self.view.table.get_children():
            self.view.table.delete(item)
        #afficher les nouveaux résultats
        for i, row in enumerate(resultats):
            tag = "evenrow" if i % 2 == 0 else "oddrow"
            self.view.table.insert("", "end", values=row, tags=(tag,))

        # Ajouter un événement de double-clic à la table
        def afficher_details(event):
            # Récupérer la ligne sélectionnée
            selected_item = self.view.table.selection()
            if not selected_item:  # Si aucune ligne n'est sélectionnée
                return

            # Récupérer les valeurs de la ligne sélectionnée
            item_values = self.view.table.item(selected_item, "values")

            # Ouvrir une nouvelle fenêtre pour afficher les détails
            fenetre_details = tk.Toplevel(self.view)
            fenetre_details.title("Détails de la Consultation")
            fenetre_details.geometry("700x450")  # Taille initiale de la fenêtre
            fenetre_details.minsize(400, 250)  # Taille minimale pour éviter que la fenêtre soit trop petite

            # Configurer la gestion du redimensionnement
            fenetre_details.grid_rowconfigure(0, weight=1)  # La ligne 0 (détails) s'étire
            fenetre_details.grid_rowconfigure(1, weight=0)  # La ligne 1 (bouton) reste fixe
            fenetre_details.grid_columnconfigure(0, weight=1)  # La colonne 0 s'étire

            # Cadre pour contenir les détails de la consultation
            frame_details = tk.Frame(fenetre_details, bg="#2E2E2E")
            frame_details.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

            # Afficher les détails de la consultation
            details_text = (
                f"ID: {item_values[0]}\n"
                f"Nom: {item_values[1]}\n"
                f"Prénom: {item_values[2]}\n"
                f"Âge: {item_values[3]}\n"
                f"Civilité: {item_values[4]}\n"
                f"Date: {item_values[5]}\n"
                f"Diagnostic: {item_values[6]}\n"
                f"Traitement: {item_values[7]}"
            )

            label_details = tk.Label(
                frame_details,
                text=details_text,
                justify="left",
                font=("Arial", 12),
                bg="#2E2E2E",
                fg="#eeeeee"
            )
            label_details.pack(pady=20, padx=20, fill="both", expand=True)

            # Bouton pour quitter la fenêtre des détails
            btn_quitter_details = ttk.Button(
                fenetre_details,
                text="Quitter",
                command=fenetre_details.destroy,
                width=3
            )
            btn_quitter_details.grid(row=1, column=0, pady=10, sticky="ew")  # Ancré en bas

        # Lier l'événement de double-clic à la table
        self.view.table.bind("<Double-1>", afficher_details)

    def afficher_derniere(self):
        """Affiche les dernières consultations dans une nouvelle fenêtre."""
        resultats, error = derniere_consultations()
        if error:
            messagebox.showerror("Erreur", error)
            return

        if not resultats:
            messagebox.showinfo("Information", "Aucune consultation récente à afficher.")
            return

        # Création de la nouvelle fenêtre
        nouvelle_fenetre = tk.Toplevel(self.view)
        nouvelle_fenetre.title("Historique Consultations")
        nouvelle_fenetre.geometry("800x400")

        # Création de la barre de défilement verticale
        scroll_y = tk.Scrollbar(nouvelle_fenetre, orient="vertical")
        scroll_y.pack(side="right", fill="y")

        # Création de la table Treeview pour afficher les consultations
        table = ttk.Treeview(
             nouvelle_fenetre,
            columns=("ID", "Nom", "Prénom", "Âge", "Civilité", "Date", "Diagnostic", "Traitement"),
            show="headings",
            yscrollcommand=scroll_y.set
        )   

        # Configuration des en-têtes de la table avec des largeurs réduites
        table.heading("ID", text="ID")
        table.heading("Nom", text="Nom")
        table.heading("Prénom", text="Prénom")
        table.heading("Âge", text="Âge")
        table.heading("Civilité", text="Civilité")
        table.heading("Date", text="Date")
        table.heading("Diagnostic", text="Diagnostic")
        table.heading("Traitement", text="Traitement")

        # Configuration des largeurs des colonnes
        table.column("ID", width=50, anchor="center")
        table.column("Nom", width=100, anchor="center")
        table.column("Prénom", width=100, anchor="center")
        table.column("Âge", width=50, anchor="center")
        table.column("Civilité", width=70, anchor="center")
        table.column("Date", width=100, anchor="center")
        table.column("Diagnostic", width=150, anchor="center")
        table.column("Traitement", width=150, anchor="center")

        # Insertion des résultats dans la table
        for i, row in enumerate(resultats):
            tag = "evenrow" if i % 2 == 0 else "oddrow"
            table.insert("", "end", values=row, tags=(tag,))

        # Configuration de la barre de défilement
        table.pack(fill="both", expand=True)
        scroll_y.config(command=table.yview)

        # Bouton pour quitter la fenêtre des consultations
        btn_quitter = ttk.Button(nouvelle_fenetre, text="Quitter", command=nouvelle_fenetre.destroy)
        btn_quitter.pack(pady=10)

        # Ajouter un événement de sélection à la table
        def afficher_details(event):
            # Récupérer la ligne sélectionnée
            selected_item = table.selection()
            if not selected_item:  # Si aucune ligne n'est sélectionnée
                return

            # Récupérer les valeurs de la ligne sélectionnée
            item_values = table.item(selected_item, "values")

            # Ouvrir une nouvelle fenêtre pour afficher les détails
            fenetre_details = tk.Toplevel(nouvelle_fenetre)
            fenetre_details.title("Détails de la Consultation")
            fenetre_details.geometry("500x300")

            # Afficher les détails de la consultation
            details_text = (
                f"ID: {item_values[0]}\n"
                f"Nom: {item_values[1]}\n"
                f"Prénom: {item_values[2]}\n"
                f"Âge: {item_values[3]}\n"
                f"Civilité: {item_values[4]}\n"
                f"Date: {item_values[5]}\n"
                f"Diagnostic: {item_values[6]}\n"
                f"Traitement: {item_values[7]}"
            )

            label_details = tk.Label(fenetre_details, text=details_text, justify="left", font=("Arial", 12),bg="#2E2E2E",fg="#eeeeee")
            label_details.pack(pady=20, padx=20,fill="both", expand=True)

            # Bouton pour quitter la fenêtre des détails
            btn_quitter_details = ttk.Button(fenetre_details, text="Quitter", command=fenetre_details.destroy)
            btn_quitter_details.pack(pady=10)

        # Lier l'événement de double-clic à la table
        table.bind("<Double-1>", afficher_details)
    # Dans controller.py, ajoutez cette méthode à la classe Controller :
    def quitter(self):
        """Ferme l'application"""
        self.view.destroy()  # Appelle la méthode destroy de la vue pour fermer l'application