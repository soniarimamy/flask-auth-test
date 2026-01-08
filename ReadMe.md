# Flask Auth Test – Mini Projet de Tests Logiciels

## 📌 Présentation du projet

Ce projet est une application web simple développée avec **Flask (Python)**, permettant de démontrer
les différents types de tests logiciels :
- Tests unitaires
- Tests fonctionnels (UI)
- Tests de performance et de charge

Il s’inscrit dans le cadre d’un **TP de vérification, validation et test logiciel**.

---

## 🎯 Objectifs du projet

- Implémenter une fonctionnalité d’authentification
- Tester la logique métier avec PyTest
- Tester le comportement utilisateur avec Selenium
- Tester la performance de l’API avec Apache JMeter
- Concevoir et appliquer un plan de test fonctionnel

---

## 🗂️ Arborescence du projet
```
flask-auth-test/
├── app.py
├── requirements.txt
├── .venv/
├── templates/
│ ├── login.html
│ └── home.html
├── static/
│ └── style.css
├── docs/
│ ├── PLAN_DE_TEST_Flask_Auth.docx
│ └── PLAN_DE_TEST_Flask_Auth.pdf
├── tests/
│ ├── __init__.py
│ ├── test_auth_unit.py
│ └── test_auth_selenium.py
├── jmeter/
│ └── flask_auth_test_PAQ.jmx
└── README.md
```

---

## ⚙️ Fonctionnalités testées

- Authentification avec login et mot de passe
- Vérification des champs obligatoires
- Gestion des erreurs (login/mot de passe invalide)
- Redirection vers la page d’accueil
- Affichage d’une notification (SnackBar)

---

## ▶️ Lancer l’application Flask

### 1. Activer l’environnement virtuel
```
venv\Scripts\activate
```

### 2. Lancer le serveur Flask
python app.py

### 3. Accéder à l’application
http://localhost:5000

## 🧪 Tests unitaires – PyTest
### Objectif
Vérifier la logique métier de l’API /login.

### Commande
```
pytest -v
```

### Résultat attendu
- Tous les tests passent (PASSED)  
- Statuts HTTP corrects (200, 400, 401)

## 🌐 Tests fonctionnels – Selenium
### Objectif
Simuler le comportement réel d’un utilisateur :  
- Remplissage du formulaire  
- Clic sur le bouton  
- Redirection ou message d’erreur  
- Lancer le test Selenium  
- Démarrer l’application Flask  

### Lancement de test de fonctionnalité :
```
pytest tests/test_auth_selenium.py -v
```

### Comportement observé
- Le navigateur s’ouvre automatiquement  
- Les champs sont remplis  
- La page /home s’affiche si le login est valide  
- Le navigateur se ferme après le test  

## 🚀 Tests de performance – Apache JMeter
### Objectif
Mesurer :
- Temps de réponse de l’API
- Taux d’erreur
- Comportement sous charge  

### Étapes
- Ouvrir Apache JMeter
- Charger le fichier : jmeter/flask_auth_test_PAQ.jmx
- Lancer le test (bouton ▶)

### Indicateurs analysés
- Latence 
- Débit (requests/sec)
- Nombre d’utilisateurs simultanés  