# Duplicate publications (RECONCILED 2026-07-21)

Surfaced during enrichment: the same paper appeared under multiple bibkeys because
the preprint/repository title differed slightly from the published title, so the
AMEND-3 dedup (normalized-title match) did not catch them.

**Status: reconciled.** `scripts/dedup.py` removed the 30 duplicate entries below
(374 -> 344 publications), merging the arXiv `eprint` identifier into the kept
entry where the kept version lacked one (11 entries gained a preprint pointer:
arshad2024evaluating, gamdha2025gratev2, kim2025soybean, rabeh2025benchmarking,
saurabh2023cyrsoxs, riera2021deep, pokuri2022algorithm, pokuri2019interpretable,
nagasubramanian2019plant, nagasubramanian2018hyperspectral, dyja2018parallel).
The table below is retained as the record of what was merged into what.

| Keep (published) | Duplicates to remove | Paper |
| --- | --- | --- |
| `arshad2024evaluating` (Plant Phenomics) | `arshad2024evaluatingb` (arXiv), `arbab2024evaluating` (ISU repo) | Evaluating NeRFs for 3D Plant Geometry Reconstruction |
| `duke2024mix` (J. Chem. Ed.) | `duke2024mixb` (ISU repo) | In the Mix workshop |
| `gamdha2025gratev2` (Materials Advances) | `gamdha2024gratev2` (arXiv) | GRATEv2 |
| `kim2025soybean` (Plant Phenome J.) | `kim2024soybean` (arXiv) | Soybean maturity from 2D contour plots |
| `rabeh2025benchmarking` (Comms. Eng.) | `rabeh2024geometry` (arXiv, "Geometry Matters") | Benchmarking SciML for flow around complex geometries |
| `jignasu2024stitch` (STITCH) | `jignasu2024sdfconnect` (same work: sparse point cloud + persistent homology, single connected component) | Topology-constrained neural surface reconstruction |
| `chiteri2023dissecting` (Plant Phenome J.) | `chiteri2023dissectingb` (ISU repo) | Genetic architecture of mungbean leaf morphology |
| `berzina2023electrokinetic` (ACS Sensors) | `berzina2022electrokinetic` (ChemRxiv) | Electrokinetic enrichment + electrochemical nucleic acid detection |
| `saurabh2023cyrsoxs` (J. Appl. Cryst.) | `saurabh2022cyrsoxs` (arXiv) | CyRSoXS GPU virtual instrument for P-RSoXS |
| `chiteri2022dissecting` (Frontiers Plant Sci.) | `chiteri2021dissecting` (ISU repo) | Root phenotypic/genotypic variability of Iowa mung bean |
| `rairdin2022deep` (Frontiers Plant Sci.) | `rairdin2022nappn` (NAPPN conf. abstract) | Deep-learning phenotyping + GWAS of soybean sudden death syndrome |
| `cho2021differentiableb` (NeurIPS) | `cho2021differentiable` (ISU repo, "Piecewise Polynomial Functions") | Differentiable spline approximations |

| `riera2021deep` (Plant Phenomics) | `riera2020deep`, `riera2020deepb` (both arXiv) | Deep multiview image fusion for soybean yield estimation |
| `botelho2020deepb` (arXiv) | `botelho2020deep` (ISU repo) | Deep generative models that solve PDEs (distributed training) |
| `kommajosula2019high` (arXiv) | `kommajosula2019highb` (arXiv, identical) | Automated prediction of inertial-microfluidic focusing patterns |
| `gao2018multirobotb` (Robotics) | `gao2018multirobot` (Preprints.org) | Multirobot system for distributed plant phenotyping |
| `pokuri2022algorithm` (ACM TOMS) | `pokuri2018paryopt`, `pokuri2018paryoptb` (both arXiv) | PARyOpt parallel asynchronous Bayesian optimization software |
| `pokuri2019interpretable` (npj Comput. Mater.) | `pokuri2018interpretable` (arXiv) | Interpretable deep learning for microstructure-property exploration |
| `sharma2018transferb` (arXiv) | `sharma2018transfer` (ISU repo) | Transfer-operator framework for monitoring building indoor environments |
| `nagasubramanian2019plant` (Plant Methods) | `nagasubramanian2018explaining` (arXiv) | Explainable hyperspectral plant disease identification (charcoal rot) |
| `shook2021crop` (PLoS ONE) | `shook2018integrating` (bioRxiv) | Integrating genotype + weather for soybean yield prediction |
| `nagasubramanian2018hyperspectral` (Plant Methods) | `nagasubramanian2017hyperspectral`, `nagasubramanian2017hyperspectralb` (both arXiv) | Hyperspectral band selection (GA + SVM) for charcoal rot |
| `dyja2018parallel` (SIAM J. Sci. Comput.) | `dyja2016massively` (arXiv) | Massively parallel-in-space-time adaptive finite element framework |
| `busch2011near` (arXiv) | `busch2011rapid` (repo, likely same work) | Real-time tip-sample force estimation for high-speed AFM |
| `wodo2011graph` (arXiv) | `wodo2011graphb` (arXiv, identical) | Graph-based morphology characterization for organic solar cells |

Also note: `chiteri2022nappn` (NAPPN conf. abstract, already enriched) is the conference-abstract precursor of `chiteri2023dissecting` (leaf morphology GWAS) and is a dedup candidate too.

Note: a fuller dedup pass over the whole bibliography (fuzzy-title, arXiv-vs-DOI)
would likely find more; this list is only what enrichment happened to surface.

## Reconciled 2026-12-27

| Keep (published) | Duplicate removed | Paper |
| --- | --- | --- |
| `yang2026molgen` (Comput. Materials Science) | `yang2025molgen` (ChemRxiv, "pi-conjugated molecules" title) | MolGen-Transformer |
