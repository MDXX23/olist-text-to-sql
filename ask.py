import getpass
import re
import mysql.connector
import ollama

# 1. Lire la structure de la base
with open("schema.txt", encoding="utf-8") as f:
    schema = f.read()

question = input("Ta question : ")

prompt = f"""Tu es un expert MySQL. Voici la structure de la base :
{schema}
Écris uniquement une requête SELECT qui répond à la question suivante.
Réponds seulement avec le SQL, sans explication.
Question : {question}"""

# 2. Demander la requête au modèle
reponse = ollama.chat(
    model="qwen2.5-coder:7b",
    messages=[{"role": "user", "content": prompt}],
)
sql = reponse["message"]["content"]

# 3. Enlever les balises ```sql et ``` autour de la requête
sql = re.sub(r"```(sql)?", "", sql).strip()
print("\nRequête générée :\n", sql, "\n")

# 4. Refuser tout ce qui n'est pas un SELECT
if not sql.upper().startswith("SELECT"):
    print("Requête refusée : ce n'est pas un SELECT.")
    raise SystemExit

# 5. Exécuter la requête dans MySQL et afficher les lignes
conn = mysql.connector.connect(
    host="localhost",
    user="olist_lecture",
    password=getpass.getpass("Mot de passe MySQL : "),
    database="olist",
)
cur = conn.cursor()
cur.execute(sql)
for ligne in cur.fetchall():
    print(ligne)
conn.close()