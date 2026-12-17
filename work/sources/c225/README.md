# Replaying §225 of the π₂₀₀(S³) calculation

Start with **section225.md**. It records the proposed conditional length ceiling 323 at 2. The earlier proposed §224 is included for context. The master audit supplies the prior hypotheses and the later layer allowances. This is a numerical reproducibility package and a proposed mathematical argument. It does not check the topology automatically.

## Short check

Use standard Python 3 with assertions enabled. Run in the extracted directory.

```sh
python3 replay.py
python3 verify.py
```

The first program checks the finite bounds, the two product tests, the selected nonoverlapping demands and the recorded unstable ranks. It runs 190 small lambda-algebra comparisons. It also checks the rebuilt prefix against the prior §223 resolution, verifies a smaller control calculation, and prints formulas containing any missing ranks explicitly. In each printed row add the ranks in the missing list to each constant before using it. The second program is the earlier §223 first-layer check. A SHA-256 manifest is included. Run `python3 manifest.py` to check it.

## Full unstable computation

Use a fresh working directory for each offset. The examples assume a C++17 compiler and a POSIX system. Leave assertions enabled. On Apple Silicon, -mcpu=native can be added.

```sh
c++ -O3 -std=c++17 -pthread resolve.cpp -o resolve
c++ -O3 -std=c++17 -pthread last.cpp -o last
mkdir small
(cd small && ../resolve 134 13 4 0 > result.txt 2> progress.log)
cmp small/result.txt data/control134.txt
(cd small && ../last 134 13 4 147)
mkdir full
(cd full && ../resolve 200 19 5 0 > result.txt 2> progress.log)
python3 replay.py --raw full/result.txt
```

The command arguments for resolve are offset, final stage, worker count and starting stage. The offset 200 means the target at stage s is internal degree 200+s. The final stage can be increased to 22 to test subsequent cuts. The large run may take hours and needs several GB of temporary disk and memory. Only the last stages are kept. To continue from stage j after interruption, use starting stage j+1 in the same directory with the same offset and a completed stagej.bin. Retain the earlier complete log rows and drop rows of a partially computed stage before concatenating the new log. Checkpoint integers have native byte order. No checkpoint file from outside a trusted run should be read as input.

Each output line records s, t, new generators, preceding kernel, positive-domain rank, positive-domain dimension, nullity there and fresh kernel count. The sentinel -1 at the final degree of a stage indicates that this row is for computing the next kernel only. Stage zero uses the augmentation convention. Stage j does not need any unknown generators of stage j−1 in the single extra degree at the top, because the tested differentials there have decomposable target. More precisely, a generator at the same degree cannot occur in any positive word.

For a shorter reproduction through filtration 11, use a new directory.

```sh
mkdir two
(cd two && ../resolve 200 10 5 0 > result.txt 2> progress.log)
(cd two && ../last 200 11 4 211 > last11.txt 2> last11.log)
```

The first run gives the filtration-ten deficit zero and the next kernel. The second computes the filtration-eleven deficit directly from stage10.bin. The last command takes offset, target filtration, workers and target internal degree. It avoids constructing the full next module. The full run provides a second algorithm for obtaining the same deficit. The archived run continued through stage eleven to check this result, and used the same projection method at the next degree. For the other two direct checks, run the following commands inside the checkpoint directory at the respective stages.

```sh
../last 200 10 3 210
../last 200 12 4 212
```

The first command needs stage9.bin, retained immediately after stage ten. Run it before stage eleven replaces the older checkpoint. The second needs stage11.bin.

## Why the two algorithms work

The paired elimination in resolve.cpp uses increasing generator order and reverse lexicographic order for the admissible words within each degree. The largest encoded term leads. Propagating an admissible prefix of the leading word preserves the lead, since every Adem correction has a larger first altered letter and unstable terms vanish. In the differential image the program reuses only those pivots whose leads remain admissible and nonzero. Other columns undergo binary elimination with the domain part carried along. Each pivot collision keeps the smaller domain lead, so the domain remains triangular. Each fresh independent kernel lead that is still missing from the positive image is filled by a new minimal generator. The inherited kernel leads are positive multiples by construction. The assertion that old kernel equals positive rank plus the number of new generators checks every completed degree. Section 223.5 explains the relation to unstable Ext.

The direct calculation in last.cpp projects the preceding kernel at the target degree along the independent inherited leading multiples. There is one coordinate per fresh lead. A fresh lead gets a unit coordinate and an inherited lead gets the sum of the already determined coordinates of its lower terms. The other ambient coordinates are zero. This projection kills the inherited vectors and restricts to an isomorphism on the quotient by their span by triangularity.

It remains to test single positive square multiples of all fresh cycles in smaller degrees. To check sufficiency, take a single square applied to any earlier basis cycle. For a cycle inherited by prefix b, an admissible outer prefix a gives an inherited vector, or zero by instability. If a<2b, Adem rewrites the product using strictly larger outer squares a+b−j, since j≤a/2<b. Expand each inner result in the earlier kernel basis. Descending induction on the outer square proves the spanning claim. When a few missing coordinates remain, the program builds the annihilator of the accumulated image and tests new vectors against all its basis functionals. A zero test discards only vectors already in the image.

The prior calculation used a different selection of candidates. Only ranks and kernel dimensions need agree. The fresh machine log in data/rebuilt.txt runs through stage eleven. The entries in rows.csv for stages 13–19 are transcribed totals from the earlier run. There are no stored binary witnesses for those rows in this package. The full command is the way to check them from scratch. The stored controls at offset 134 have nonzero deficits 4, 2 and 6 in stages 11–13.

## Stable inputs

The needed sphere tables, h₀ products, and small chart extracts are provided. The January 13, 2025 sphere data were extracted from the archived S0.js in the §217 certificate, with the multiplication table and complete d₂ rows from the §202 input inside it. The original data sources are linked in §§224–225. Extracting again is optional.

```sh
python3 extract.py /path/to/PI200_section217_certificate.zip
```

The extractor checks the hash of the outer archive and the primary input tables, then verifies the frozen extracts. The program moore.py implements the two-cell and sphere ranks. The chart IDs are zero-based indices within this snapshot. Generator counts on the higher layers, the project comparison arguments, and the unstable convergence premise are inputs to this calculation.
