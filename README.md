# `automata_extensions` — Extension pédagogique de `automata-lib` (9.2.0)

> **Python 3.11** (compatible `>= 3.10`) · **Base :** `automata-lib==9.2.0` · **Architecture :** Mixins purs & immuabilité · **Licence :** MIT

`automata_extensions` enrichit la bibliothèque Python **`automata-lib==9.2.0`** sans jamais modifier son code source d'origine. Conçue selon une architecture modulaire par **héritage multiple et mixins purs**, elle couvre l'ensemble des algorithmes classiques de théorie des langages et des automates finis :

* **Analyse de graphes et structure** : parcours en largeur (`bfs`) et en profondeur (`dfs`), accessibilité, coaccessibilité, états utiles, émondage (`trim`), sous-automates induits, détection de cycles, composantes fortement connexes (algorithme de Tarjan), vacuité et finitude.
* **Déterminisation, complétion et minimisation** : fermetures $\varepsilon$, suppression des $\varepsilon$-transitions, déterminisation par sous-ensembles (`to_dfa`), complétion avec état puits `'⊥'`, complément, minimisation de Myhill–Nerode avec affichage de la table triangulaire des paires distinguables (`minimize`, `minify`, `print_pair_table`), automate quotient et minimisation de Brzozowski.
* **Opérations rationnelles et relations** : produit cartésien, union, intersection, différence, inclusion, égalité, génération de contre-exemples, isomorphisme, clôture par préfixe, quotients gauche/droit par un mot, automate des résiduels, morphismes et morphismes inverses.
* **Expressions régulières, algèbre et grammaires** : construction de Thompson (`from_regex`), conversion vers expression régulière par élimination d'états (`to_regex`, `to_regex_optimum`) ou par le lemme d'Arden (`to_regex_arden`), monoïde syntaxique (`syntactic_monoid`), et conversion bidirectionnelle avec les grammaires régulières linéaires droites (`Grammar`, `DerivationStep`).
* **Visualisation et simulation** : export Graphviz DOT, LaTeX TikZ autonome, SVG, PNG, PDF, trace d'exécution textuelle (`run`, `execution_trace`) et lecteur HTML/SVG interactif pas-à-pas (`animate`).

---

## Navigation rapide dans le dépôt

| Ressource | Emplacement | Rôle |
| :--- | :--- | :--- |
| **Code source** | [`automata_extensions/`](automata_extensions/) | Package principal (mixins `ExtendedFA`, `ExtendedDFA`, `ExtendedNFA`, `ExtendedGNFA`, `Grammar`) |
| **Documentation exhaustive (PDF)** | [`docs/documentation_exhaustive.pdf`](docs/documentation_exhaustive.pdf) | Manuel complet : toutes les classes/méthodes avec exemples minimaux copier-coller-exécuter |
| **Exemples d'usage courant** | [`examples/`](examples/) | Scripts Python commentés et exécutables illustrant chaque domaine de la bibliothèque |
| **Notebook de démonstration** | [`notebooks/demonstration.ipynb`](notebooks/demonstration.ipynb) | Démonstration interactive pas-à-pas avec sorties enregistrées |
| **Tests unitaires** | [`tests/`](tests/) | Suite complète `pytest` (cas nominaux, limites, vides, inaccessibles et validation des exemples) |
| **Vidéo de présentation** | [`demo/`](demo/) | Démonstration vidéo du projet et de son architecture |
| **Licence & Dépendances** | [`LICENSE`](LICENSE) · [`requirements.txt`](requirements.txt) | Licence MIT d'`automata-lib` conservée et liste des dépendances |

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