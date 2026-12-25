\# Olist : text-to-SQL avec un LLM local



Un assistant qui transforme une question en français en requête MySQL, l'exécute et affiche le résultat. Tout tourne en local, sans clé d'API payante.



\## Fonctionnement



1\. `schema.py` lit la structure de la base et l'écrit dans `schema.txt`.

2\. `ask.py` envoie cette structure et ta question à un modèle local (Ollama, `qwen2.5-coder:7b`).

3\. Le modèle répond avec une requête SQL.

4\. Le script retire les balises Markdown, vérifie que la requête commence par `SELECT`, puis l'exécute dans MySQL.



Le schéma de la base sert de contexte au modèle avant la génération : c'est une forme simple de RAG (retrieval-augmented generation).



\## Sécurité



\- Le script se connecte avec un utilisateur MySQL en lecture seule, qui n'a que le droit `SELECT`.

\- Test effectué : `DROP TABLE` est refusé (`ERROR 1142`).

\- Les mots de passe sont saisis à l'exécution et ne sont jamais écrits dans le code.



\## Installation



```

pip install mysql-connector-python ollama

ollama pull qwen2.5-coder:7b

```



Les données viennent du dataset Olist (Kaggle, `olistbr/brazilian-ecommerce`), importées dans MySQL 8.0.



\## Utilisation



```

python schema.py

python ask.py

```



Exemple de question : `combien de clients par état`.



!\[Résultat](capture\_rag.png)



\## Limites observées



\- Une question mal formulée peut donner une requête hors sujet. Avec « combien de client pat etat », le modèle a filtré sur `'SP'` au lieu de regrouper par état.

\- Le modèle peut inventer des tables qui n'existent pas. Avant de fournir le schéma, il a créé une table `clients`.

\- Le script vérifie seulement que la requête commence par `SELECT`. Il ne vérifie pas que la réponse correspond à la question.



\## Pistes



\- Ajouter un RAG sur les commentaires clients (`olist\_order\_reviews\_dataset`) pour répondre à des questions sur du texte.

\- Afficher les noms de colonnes avec les résultats.

