# The stable eleven-cell calculation

The [detector](detector.md) forces $p_{5518}=1$ on the stable Moore chart. The [comparison in the 200-stem](../15-prime2-comparison/) carries this result to three rank losses, removing 74 candidate pairs.

1. [Geometry](geometry.md) constructs the complex and its attaching maps.
2. [Signed corrections](corrections.md) explains how the primary paths enter the test.
3. [Sphere product](sphere.md) supplies the stable input.
4. [Detector](detector.md) combines these data in the third differential.
5. [Moore swap](swap.md) gives a second comparison with $p_{2099}$.

For the finite calculations, run the commands below from this directory with ARCHIVE pointing to the extracted [archive/pre-simplify](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify) tag.

    python3 -B checks.py ARCHIVE
    python3 -B sphere.py ARCHIVE
    python3 -B detector.py ARCHIVE
    python3 -B swap.py ARCHIVE
