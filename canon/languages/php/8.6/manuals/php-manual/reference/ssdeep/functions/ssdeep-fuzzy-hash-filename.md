<!-- Source: PHP Documentation, php/doc-en, reference/ssdeep/functions/ssdeep-fuzzy-hash-filename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssdeep_fuzzy_hash_filename

Create a fuzzy hash from a file

# Description

    string ssdeep_fuzzy_hash_filename(string $file_name)

`ssdeep_fuzzy_hash_filename` calculates the hash of the file specified by `file_name` using [context-triggered piecewise hashing](https://dfrws.org/2006/proceedings/12-Kornblum.pdf), and returns that hash.

# Parameters

`file_name`  
The filename of the file to hash.

# Return Values

Returns a string on success, `false` otherwise.
