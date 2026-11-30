<!-- Source: PHP Documentation, php/doc-en, reference/ssdeep/functions/ssdeep-fuzzy-hash.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssdeep_fuzzy_hash

Create a fuzzy hash from a string

# Description

    string ssdeep_fuzzy_hash(string $to_hash)

`ssdeep_fuzzy_hash` calculates the hash of `to_hash` using [ context-triggered piecewise hashing](https://dfrws.org/2006/proceedings/12-Kornblum.pdf), and returns that hash.

# Parameters

`to_hash`  
The input string.

# Return Values

Returns a string on success, `false` otherwise.
