# Replay guide

The proof is in [rows.md](rows.md), with the [mapping and rank criterion](../moore_layers.md) one directory up. The role of the finite computations is to determine the primary ranks. Further conclusions require the project’s ordinary comparison and filtered-lifting assumptions.

Use a C++17 compiler and Python 3. Run commands in this directory as displayed in [rows.md](rows.md). The executable programs print dimension records to standard output and progress to standard error. **verify.py** checks the saved ranks, prefix counts and final inequalities. **moore_check.py** one level up verifies the numerical thresholds and costs. Its optional first argument is the archived layers.json and the second is any compatible allowed-pair CSV.

The finite calculations use the user’s historical Pi200-work-log.zip under work/higher. The original fifth.cc and lower/bar.cc implement the Steenrod module and the normalized relative bar. The lower/perturb.cc prefix reduction is retained with higher resource caps. The lower/hbar.cc right-coefficient algorithm supplies the product test. The compressed pivot code, extended coefficient calculation, reversed enumeration and checks are additions for this calculation.

The saved **outgoing.log** includes a resource stop after the completed rows through filtration eight. Only the completed rows enter the proof. The two remaining rows are supplied by **bits.out** and checked in reverse order in **reverse.out**. The replay commands avoid the costly incomplete row in the older reducer. The projected comparison with the ordinary unstable group remains subject to the earlier incoming map.
