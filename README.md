# pairwise-preference-cycles

## Français

Trouver les cycles de préférences et un classement optimal borné.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m pairwise_preference_cycles examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Rend les cycles majoritaires et cherche exactement les ordres de Kemeny qui minimisent les votes en désaccord, jusqu’à huit candidats. Les comparaisons absentes restent visibles et les optima multiples sont conservés.

### Limites

Votes fournis, recherche factorielle bornée, pas vérité universelle sur les modèles ni correction des biais de juge. Absence de votes n’est pas preuve d’égalité.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Find preference cycles and a bounded optimal ranking.

Synthetic data; no network access or secret required.

```sh
python -m pairwise_preference_cycles examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Reports majority cycles and exactly searches Kemeny orders minimizing disagreement votes for up to eight candidates. Missing comparisons remain visible and multiple optima are preserved.

### Limits

Supplied votes and bounded factorial search, no universal model truth or judge-bias correction. Missing votes are not evidence of equality.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Encontrar ciclos de preferencias y una clasificación óptima acotada.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m pairwise_preference_cycles examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Informa ciclos mayoritarios y busca órdenes Kemeny exactos que minimizan desacuerdos hasta ocho candidatos. Comparaciones ausentes visibles y óptimos múltiples conservados.

### Límites

Votos suministrados y búsqueda factorial acotada, sin verdad universal de modelos o corrección de sesgo del juez. Ausencia de votos no prueba igualdad.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://www.jstor.org/stable/20026529


## Mise à jour / Update / Actualización

Le rapport distingue une égalité appuyée par des votes d’une paire sans vote.

Separate observed vote ties from missing pairwise comparisons. Zero-count rows remain missing.

Separar empates con votos observados de comparaciones ausentes. Las filas con conteo cero siguen ausentes.
