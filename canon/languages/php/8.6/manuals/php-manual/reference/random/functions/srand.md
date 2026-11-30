<!-- Source: PHP Documentation, php/doc-en, reference/random/functions/srand.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

srand

Seed the random number generator

# Description

    void srand([int $seed = null], [int $mode = MT_RAND_MT19937])

Seeds the random number generator with `seed` or with a random value if no `seed` is given.

> [!NOTE]
> As of PHP 7.1.0, `srand` has been made an alias of `mt_srand`.

# Parameters

`seed`  
Fills the state with values generated with a linear congruential generator that was seeded with `seed` interpreted as an unsigned 32 bit integer.

If `seed` is omitted or `null`, a random unsigned 32-bit integer will be used.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | `seed` is now nullable. |
| 7.1.0 | `srand` [has been made](#migration71.incompatible.rand-srand-aliases) an alias of `mt_srand`. |

# See Also

`rand`, `getrandmax`, `mt_srand`
