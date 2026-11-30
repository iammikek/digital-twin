<!-- Source: PHP Documentation, php/doc-en, reference/random/constants.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Predefined Constants

`MT_RAND_MT19937` (`int`)  
Indicates that the correct [Mt19937](https://www.math.sci.hiroshima-u.ac.jp/m-mat/MT/ARTICLES/mt.pdf) (Mersenne Twister) implementation will be used by the algorithm, when creating a `Random\Engine\Mt19937` instance using `Random\Engine\Mt19937::__construct` or seeding the global Mersenne Twister with `mt_srand`.

`MT_RAND_PHP` (`int`)  
Indicates that an incorrect Mersenne Twister implementation will be used by the algorithm, when creating a `Random\Engine\Mt19937` instance using `Random\Engine\Mt19937::__construct` or seeding the global Mersenne Twister with `mt_srand`.

The incorrect implementation is available for backwards compatibility with `mt_srand` prior to PHP 7.1.0.
