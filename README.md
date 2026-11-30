# `automata_extensions` — Extension pédagogique de `automata-lib` (9.2.0)

`automata_extensions` enrichit la bibliothèque Python **`automata-lib==9.2.0`** sans jamais modifier son code source d'origine. Conçue selon une architecture modulaire par **héritage multiple et mixins purs**, elle couvre l'ensemble des algorithmes classiques de théorie des langages et des automates finis : analyse de graphes, déterminisation, minimisation (Myhill–Nerode et Brzozowski), conversions vers expressions régulières (élimination d'états, heuristique gloutonne, lemme d'Arden), construction de Thompson, quotients, résiduels, morphismes, monoïde syntaxique, grammaires régulières, visualisation (DOT, TikZ, LaTeX, SVG, PNG, PDF) et simulation interactive HTML.

---

## 1. Installation et environnement

### Prérequis
* **Version de Python** : développé et testé sous **Python 3.11** (compatible **Python >= 3.10**).
* **Version de `automata-lib`** : **`automata-lib==9.2.0`** (version figée).
* **Outil système optionnel** : le binaire **Graphviz** (`dot`) installé et présent dans le `PATH` pour l'export direct en `SVG`, `PNG` et `PDF` (les exports `DOT`, `TikZ`, `LaTeX` et l'animation `HTML` fonctionnent en Python pur sans dépendance externe).

### Installation locale depuis la racine du dépôt

```bash
# 1. Créer et activer un environnement virtuel (recommandé)
python -m venv .venv
# Sous Linux / macOS :
source .venv/bin/activate
# Sous Windows (Git Bash) :
source .venv/Scripts/activate

# 2. Installer les dépendances
pip install -r requirements.txt

# 3. Installer l'extension en mode éditable
pip install -e .