<!-- Source: PHP Documentation, php/doc-en, reference/ssdeep/functions/ssdeep-fuzzy-compare.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssdeep_fuzzy_compare

Calculates the match score between two fuzzy hash signatures

# Description

    int ssdeep_fuzzy_compare(string $signature1, string $signature2)

Calculates the match score between `signature1` and `signature2` using [ context-triggered piecewise hashing](https://dfrws.org/2006/proceedings/12-Kornblum.pdf), and returns the match score.

# Parameters

`signature1`  
The first fuzzy hash signature string.

`signature2`  
The second fuzzy hash signature string.

# Return Values

Returns an integer from 0 to 100 on success, `false` otherwise.
