"""
Recueil complet des exemples d'usage courant de ``automata_extensions``.

Regroupe en un seul script exécutable l'ensemble des scénarios présentés
dans le README principal :
1. Analyse structurelle, parcours, émondage et minimisation (Myhill–Nerode & Brzozowski)
2. Complétion (état puits '⊥'), complément, opérations ensemblistes et contre-exemples
3. Construction de Thompson, déterminisation et conversions vers expressions régulières
4. Quotients gauche/droit, automate des résiduels, monoïde syntaxique et grammaires
5. Visualisation (Graphviz DOT, LaTeX TikZ) et simulation pas à pas (run, animate)

Exécution depuis la racine du dépôt :
    python examples/exemples_courants.py
"""

from __future__ import annotations

from automata_extensions.fa import ExtendedDFA, ExtendedNFA
from automata_extensions.grammar import DerivationStep, Grammar


def _titre(numero: int, intitule: str) -> None:
    print(f"\n{'=' * 72}")
    print(f"Exemple {numero} — {intitule}")
    print("=" * 72)


def exemple_1_analyse_et_minimisation() -> None:
    """Analyse structurelle (BFS, trim) et minimisation (Myhill–Nerode, Brzozowski)."""
    _titre(1, "Analyse structurelle, émondage (trim) et minimisation")

    # 1.a — Automate modulo 3 sur le nombre de 'a'
    d_mod3 = ExtendedDFA(
        states={"0", "1", "2"},
        input_symbols={"a", "b"},
        transitions={
            "0": {"a": "1", "b": "0"},
            "1": {"a": "2", "b": "1"},
            "2": {"a": "0", "b": "2"},
        },
        initial_state="0",
        final_states={"0"},
    )

    assert d_mod3.accepts("aababa") is True
    assert d_mod3.is_trim() is True
    assert d_mod3.is_minimal() is True
    assert len(d_mod3.equivalence_classes()) == 3

    print("Accepte 'aababa'     :", d_mod3.accepts("aababa"))
    print("Trace run('aab')     :", d_mod3.run("aab"))
    print("Classes d'équiv.     :", d_mod3.equivalence_classes())
    print("Table des paires (modulo 3) :")
    d_mod3.print_pair_table(show_round=True)

    # 1.b — Émondage (trim) d'un automate avec état inaccessible et état puits
    d_brut = ExtendedDFA(
        states={"q0", "q1", "puits", "inaccessible"},
        input_symbols={"a", "b"},
        transitions={
            "q0": {"a": "q1", "b": "puits"},
            "q1": {"a": "q1", "b": "puits"},
            "puits": {"a": "puits", "b": "puits"},
            "inaccessible": {"a": "q1", "b": "puits"},
        },
        initial_state="q0",
        final_states={"q1"},
    )
    d_emonde = d_brut.trim()
    assert d_brut.is_trim() is False
    assert d_emonde.is_trim() is True
    assert sorted(d_emonde.states) == ["q0", "q1"]
    print("États utiles (BFS)   :", list(d_emonde.bfs()))

    # 1.c — Minimisation d'un automate redondant (Myhill–Nerode vs Brzozowski)
    d_redondant = ExtendedDFA(
        states={"0", "1", "2", "3"},
        input_symbols={"a", "b"},
        transitions={
            "0": {"a": "1", "b": "2"},
            "1": {"a": "3", "b": "2"},
            "2": {"a": "1", "b": "3"},
            "3": {"a": "3", "b": "3"},
        },
        initial_state="0",
        final_states={"1", "2", "3"},
    )
    d_min = d_redondant.minify()
    d_brz = d_redondant.brzozowski_minimize()
    assert len(d_min.states) == 2
    assert d_min.is_equivalent(d_redondant) is True
    assert d_min.is_isomorphic_to(d_brz) is True
    print("États après minify() :", sorted(d_min.states))


def exemple_2_completion_et_relations() -> None:
    """Complétion avec état puits '⊥', complément, inclusion et contre-exemples."""
    _titre(2, "Complétion, complément, inclusion et contre-exemples")

    d_partiel = ExtendedDFA(
        states={"0", "1"},
        input_symbols={"a", "b"},
        transitions={"0": {"a": "1"}, "1": {"a": "0"}},
        initial_state="0",
        final_states={"0"},
        allow_partial=True,
    )
    d_complet = d_partiel.complete()
    assert d_partiel.is_complete() is False
    assert d_complet.is_complete() is True
    assert "⊥" in d_complet.states
    print("États après complete() :", d_complet.states)

    d_pair = ExtendedDFA(
        states={"0", "1"},
        input_symbols={"a"},
        transitions={"0": {"a": "1"}, "1": {"a": "0"}},
        initial_state="0",
        final_states={"0"},
    )
    d_tous = ExtendedDFA(
        states={"0"},
        input_symbols={"a"},
        transitions={"0": {"a": "0"}},
        initial_state="0",
        final_states={"0"},
    )
    d_impair = d_pair.complement()

    assert d_pair.is_included_in(d_tous) is True
    assert d_pair.union(d_impair).is_equivalent(d_tous) is True
    assert d_pair.intersection(d_impair).is_empty() is True

    ce = d_pair.counterexample(d_tous)
    assert ce == "a"
    print("Inclusion (a^2)* dans a* :", d_pair.is_included_in(d_tous))
    print("Contre-exemple minimal    :", repr(ce))


def exemple_3_thompson_et_regex() -> None:
    """Construction de Thompson, déterminisation et conversions vers regex."""
    _titre(3, "Construction de Thompson, déterminisation et expressions régulières")

    nfa = ExtendedNFA.from_regex("(a|b)*abb", input_symbols={"a", "b"})
    assert nfa.has_epsilon_transitions() is True

    dfa_min = nfa.to_dfa().minify()
    assert dfa_min.accepts("aabb") is True
    assert dfa_min.accepts("abba") is False

    rx_std = dfa_min.to_regex()
    rx_opt = dfa_min.to_regex_optimum()
    rx_arden = dfa_min.to_regex_arden()

    # Vérification d'équivalence des expressions régulières reconstruites
    for rx in (rx_std, rx_opt, rx_arden):
        rebuilt = ExtendedNFA.from_regex(rx, input_symbols={"a", "b"}).to_dfa()
        assert rebuilt.is_equivalent(dfa_min) is True

    print("DFA minimal (états)  :", len(dfa_min.states))
    print("Regex (standard)     :", rx_std)
    print("Regex (optimum)      :", rx_opt)
    print("Regex (lemme d'Arden):", rx_arden)


def exemple_4_quotients_monoide_et_grammaires() -> None:
    """Quotients, résiduels, monoïde syntaxique et grammaires régulières."""
    _titre(4, "Quotients, résiduels, monoïde syntaxique et grammaires régulières")

    d_mod3 = ExtendedDFA(
        states={"0", "1", "2"},
        input_symbols={"a", "b"},
        transitions={
            "0": {"a": "1", "b": "0"},
            "1": {"a": "2", "b": "1"},
            "2": {"a": "0", "b": "2"},
        },
        initial_state="0",
        final_states={"0"},
    )

    lq = d_mod3.left_quotient_word("a")
    rq = d_mod3.right_quotient_word("a")
    res = d_mod3.residual_automaton()
    monoid = d_mod3.syntactic_monoid()

    assert lq.accepts("aa") is True
    assert rq.accepts("aa") is True
    assert res.is_equivalent(d_mod3) is True
    assert len(monoid) == 3

    gram = d_mod3.to_grammar()
    assert isinstance(gram, Grammar)
    etapes = gram.derive("aaa")
    assert etapes is not None and all(isinstance(s, DerivationStep) for s in etapes)
    assert ExtendedDFA.from_grammar(gram).is_equivalent(d_mod3) is True

    print("Résiduels équivalents  :", res.is_equivalent(d_mod3))
    print("Ordre du monoïde       :", len(monoid))
    print("Dérivation de 'aaa'    :", etapes)


def exemple_5_visualisation_et_simulation() -> None:
    """Export Graphviz DOT, LaTeX TikZ et lecteur HTML interactif animate()."""
    _titre(5, "Visualisation (DOT, TikZ) et simulation interactive (animate)")

    d_mod3 = ExtendedDFA(
        states={"0", "1", "2"},
        input_symbols={"a", "b"},
        transitions={
            "0": {"a": "1", "b": "0"},
            "1": {"a": "2", "b": "1"},
            "2": {"a": "0", "b": "2"},
        },
        initial_state="0",
        final_states={"0"},
    )

    dot_code = d_mod3.to_dot()
    tikz_code = d_mod3.to_tikz()
    latex_code = d_mod3.to_latex()
    html_anim = d_mod3.animate("aab")

    assert "digraph Automaton" in dot_code
    assert r"\begin{tikzpicture}" in tikz_code
    assert r"\documentclass" in latex_code
    assert "<!DOCTYPE html>" in html_anim

    print("Aperçu DOT  :", dot_code.splitlines()[0], "...")
    print("Aperçu TikZ :", tikz_code.splitlines()[0], "...")
    print("HTML animé  :", len(html_anim), "caractères générés en mémoire")


def main() -> None:
    exemple_1_analyse_et_minimisation()
    exemple_2_completion_et_relations()
    exemple_3_thompson_et_regex()
    exemple_4_quotients_monoide_et_grammaires()
    exemple_5_visualisation_et_simulation()
    print("\nTous les exemples d'usage courant ont été exécutés et validés avec succès.")


if __name__ == "__main__":
    main()