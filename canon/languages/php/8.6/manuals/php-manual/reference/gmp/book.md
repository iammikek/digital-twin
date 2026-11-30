<!-- Source: PHP Documentation, php/doc-en, reference/gmp/book.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

These functions allow for arbitrary-length integers to be worked with using the GNU MP library.

> [!NOTE]
> Most GMP functions accept GMP number arguments. These are shown in this documentation as `GMP` objects. Most of these functions will also accept numeric and string arguments, so long as it is possible to convert the latter to a number. Also, if there is a more performant function that can operate on the arguments (integers only), then it will be used instead (this is done transparently). See also the `gmp_init` function.

> [!NOTE]
> The [arithmetic](#language.operators.arithmetic), [bitwise](#language.operators.bitwise), and [comparison](#language.operators.comparison) operators may be used with the `GMP` objects returned from `gmp_init` and other GMP functions.

> [!WARNING]
> Large integers must be specified as strings - otherwise, PHP will coerce them to floats, resulting in a loss of precision.
