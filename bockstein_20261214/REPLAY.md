# Replay of the joint bound

Read [joint_bound.md](joint_bound.md) first. The master log in the outputs folder gives the single combined numerical region. Some intermediate calculation notes record weaker inequalities used in the derivation.

Use Python 3.11 or later with assertions enabled. No API calls, paid workers, or downloads are needed. Run the following in the bockstein_20261214 folder.

```sh
python3 -B bounds.py
python3 -B audit_checkpoint.py
```

The first command checks the cone calculation, linked third-differential certificates, signed hidden tests, two comparison squares, and the generator and length argument. The last five upper entries are 67, 64, 64, 29 and 94 in the order L, G, a, b, a+3b. It writes certificates/bounds.json and certificates/joint_bound.json. The second command replays the original 12-dimensional coefficient checkpoint.

The raw higher-page matrices and parameter values are in certificates/page5.json. The uniform calculations are in certificates/uniform_deep.json, certificates/page4_uniform_R.json and nonlinear_agent/beta5.json. For optional reproduction from the supplied slices use

```sh
python3 -B -c "from deep import DEEP, LAST, census; census(DEEP,LAST-3,'uniform_deep')"
python3 -B page4_uniform.py
python3 -B nonlinear_agent/beta5.py
python3 -B page5.py
```

The primary comparison inputs and scalar projections are included. To rebuild the two ungauged scalar tables from these inputs with a C++17 compiler, run

```sh
clang++ -O3 -std=c++17 left/rawloop.cc -o left/rawloop
left/rawloop inputs/continuation_build/power28.alg left/full21.res left/full21.res 204 45 16 4 1 325 left/rawloop.txt -1 0 0
left/rawloop theory_agent/p36.alg theory_agent/f36.res theory_agent/f36.res 204 13 32 4 1 160 theory_agent/rw32_raw.txt -1 0 0
python3 -B -c "from compress_left import BASE,compress; compress(BASE/'left/rawloop.txt.proj',6,198,14,27)"
python3 -B strict_r.py
python3 -B joint_bound.py
```

The primary degree-36 file contains only the products needed for this comparison. The selected secondary rows in certificates/raw_R_reduction.json.gz can optionally be re-extracted by running `python3 -B strict_r.py --build` with the original Pi200-work-log.zip in Downloads. The earlier master archive is still the source for the inherited geometric hypotheses, full chart construction and predecessor ledgers. This supplement includes the projected parity rows used as inputs. It does not regenerate every prior resolution from scratch.

The archive contains no live jobs or executables. Its SHA256SUMS file records the contents as distributed, before any replay rewrites the derived outputs.
