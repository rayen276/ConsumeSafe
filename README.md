# ConsumeSafe — partie 1 : application

## Lancer
    python -m venv .venv
    source .venv/bin/activate        # Windows : .venv\Scripts\activate
    pip install -r requirements-dev.txt
    python run.py                    # puis ouvrir http://127.0.0.1:8765

## Tester
    pytest

## Modifier la liste
Éditer `data/products.json`, puis redémarrer. Pour chaque produit « boycott », renseigner la source et la date.
Les données actuelles sont des exemples à vérifier avant toute publication.

## Pour la partie 2 (pipeline)
- Tests : `pytest`
- Contrôle de santé : `GET /health`
- Production : utiliser un serveur WSGI (ex. `gunicorn run:app`), à ajouter aux dépendances
