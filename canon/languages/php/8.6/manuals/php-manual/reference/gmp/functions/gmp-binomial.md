<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-binomial.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_binomial

Calculates binomial coefficient

# Description

    GMP gmp_binomial(GMP $n, int $k)

Calculates the binomial coefficient C(n, k).

# Parameters

`n`  

`k`  

# Return Values

Returns the binomial coefficient C(n, k).

# Errors/Exceptions

Throws `ValueError` if `k` is negative. Prior to PHP 8.0.0, `E_WARNING` was issued instead.

# Changelog

| Version | Description                                         |
|---------|-----------------------------------------------------|
| 8.0.0   | This function no longer returns `false` on failure. |
