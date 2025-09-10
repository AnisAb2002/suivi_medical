import mysql.connector
# Connexion à la base de données MySQL
def connecter_bdd():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="suivi_medical."
        )
        return conn, None  # Retourne la connexion et aucune erreur
    except mysql.connector.Error as e:
        return None, f"Erreur de connexion à la base de données : {e}"  # Retourne None et l'erreur

# Fonction pour ajouter une consultation
def ajouter_consultation(data):
    conn, error = connecter_bdd()
    if conn is None:  # Si la connexion a échoué
        return False, error  # Retourne False et l'erreur

    cursor = conn.cursor()
    query = """
    INSERT INTO suivi_medical (nom, prénom, age, civilité, datedeconsultation, diagnostic, traitement)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    try:
        cursor.execute(query, data)
        conn.commit()
        return True, "Consultation ajoutée avec succès."  # Retourne True et un message de succès
    except mysql.connector.Error as e:
        return False, f"Erreur lors de l'ajout : {e}"  # Retourne False et l'erreur
    finally:
        cursor.close()
        conn.close()

# Fonction pour rechercher des consultations par nom
def rechercher_consultations(nom):
    conn, error = connecter_bdd()
    if conn is None:  # Si la connexion a échoué
        return [], error  # Retourne une liste vide et l'erreur

    cursor = conn.cursor()
    if nom.strip():  # Vérifie si le champ de recherche n'est pas vide
        query = "SELECT * FROM suivi_medical WHERE nom LIKE %s"
        cursor.execute(query, (f"%{nom}%",))
    else:
        return [], "Le champ de recherche est vide."  # Retourne une liste vide et un message d'erreur

    try:
        resultats = cursor.fetchall()
        return resultats, None  # Retourne les résultats et aucune erreur
    except mysql.connector.Error as e:
        return [], f"Erreur lors de la recherche : {e}"  # Retourne une liste vide et l'erreur
    finally:
        cursor.close()
        conn.close()

# Fonction pour récupérer les consultations
def derniere_consultations():
    conn, error = connecter_bdd()
    if conn is None:  # Si la connexion a échoué
        return [], error  # Retourne une liste vide et l'erreur

    cursor = conn.cursor()
    query = "SELECT * FROM suivi_medical ORDER BY datedeconsultation DESC"
    try:
        cursor.execute(query)
        resultats = cursor.fetchall()
        return resultats, None  # Retourne les résultats et aucune erreur
    except mysql.connector.Error as e:
        return [], f"Erreur lors de la récupération des dernières consultations : {e}"  # Retourne une liste vide et l'erreur
    finally:
        cursor.close()
        conn.close()