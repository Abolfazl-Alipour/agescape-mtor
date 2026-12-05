# mTOR verification log, run Dec 5, 2026 by the paper 2 coordinator

## 1. What was verified

1. Clean copy of the staging repo at ~/workspace/paper2-staging/agescape-mtor was copied to /tmp/mtor-verify.
2. A fresh venv was built at ~/workspace/mtor-paper/.venv with pandas, numpy, scipy, statsmodels, pytest, matplotlib, h5py, rdata.
3. Stats rebuild: python -m scripts.run_mtor_stats rebuilt results/mtor-stats-all.csv (3,152 rows) and results/mtor-verdicts.csv (628 rows) from the committed score tables alone.
4. Headline check: python scripts/mtor_verify_headlines.py returned ALL HEADLINE NUMBERS VERIFIED, 0 failures.
5. Test suite: 14 passed in a real git repo (git init copy at /tmp/mtor-git). One failure seen first in /tmp/mtor-verify was an artifact only: that copy was not a git repo, so git check-ignore returned 128. In a git repo the gitignore test passes.

## 2. Rebuild vs committed verdicts, tolerant comparison

1. Verdict, verdict detail, status, reason, sex adjusted: 0 real differences across all 628 rows.
2. Numeric columns: max relative difference 9.98e-13 in verdicts, 1.42e-10 in stats. Both are float text formatting only.
3. The only true gaps are the documented PsychAD slope blanks: slope_per_year, slope_se, slope_p are blank in the rebuild for 54 verdict rows and 378 stats rows, because the by-sex aggregate cannot rebuild slopes. No verdict depends on them. This matches the staging README.
4. An early naive string comparison flagged 190 verdict rows as different. All 190 were NaN vs empty string artifacts on untestable rows with no verdict. No real verdict changed.

## 3. Headline numbers rechecked directly from /tmp/mtor-verdicts-committed.csv

1. Gao heart, primary score, 13 tested: 10 flat, 3 declining. Cardiomyocyte flat, donors 20 young, 53 mature, 42 old, diff minus 0.1062, q 0.2386. Endocardial minus 0.1854, q 0.0357. Fibroblast minus 0.1637, q 0.0357. Lymphatic endothelial cell minus 0.2435, q 0.0357.
2. Yazar blood, primary score, 18 tested: 17 rising, 1 flat, 0 declining. Significant rising 13 of 17. The 16 primary types all rise, 12 significantly. The 13th significant rise is MAIT, a secondary type.
3. PsychAD brain, controls only, 27 types: 7 rising, 17 flat, 3 declining. OPC is the only significant rise, plus 0.0803, q 0.0478. Declining types are all vascular: endothelial minus 0.2375, q 0.0478; pericyte minus 0.2199, q 0.0478; vascular leptomeningeal cell minus 0.4842, q 0.0026.
4. HBCC brain, 20 tested: 19 flat, 1 rising trend. MSSM brain, 20 tested: 15 flat, 5 rising trends. Neither has a declining neuron type.
5. TMS mouse, 55 tested: 39 flat, 15 rising trends, 1 declining (kidney fenestrated cell, minus 0.1854, q 0.0206). Cardiomyocyte untestable, 1 donor per bin.
6. Worm, 9 tested: 5 flat, 3 declining, 1 rising trend. Neuron flat, minus 0.1342, q 0.1690. Declines hold against day 1 only, not against day 6.
7. Fly AFCA, 86 tested: 78 rising, 6 flat, 2 declining. 52 of the 78 rising are significant.

## 4. Denominator note for the manuscript

1. The split plan says Yazar 16 of 16 primary types rise, 12 significantly. The production doc says 17 of 18 rising, 13 significantly. Both are correct with different denominators. The manuscript must state the denominator every time: 16 primary types, 18 tested types including MAIT secondary and plasmablast exploratory.

## 5. Paper 1 of record, updated Dec 5

1. The task brief named package ab120d3. MEMORY.md was updated during this session: the current package is agescape-41bf42a, 47 pages, 78 references, abstract 2,611 characters after a Dec 5 one-word clarification. Title is unchanged: Disjointed aging-associated transcriptomic changes and local cell-type fraction shifts across mammals and invertebrates. The 577-test family is the only correction family reported. The 605 and 399 families stay cut.
