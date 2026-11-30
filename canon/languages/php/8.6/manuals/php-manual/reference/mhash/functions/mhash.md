<!-- Source: PHP Documentation, php/doc-en, reference/mhash/functions/mhash.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mhash

Computes hash

# Description

    string mhash(int $algo, string $data, [string $key = null])

`mhash` applies a hash function specified by `algo` to the `data`.

# Parameters

`algo`  
The hash ID. One of the `MHASH_hashname` constants.

`data`  
The user input, as a string.

`key`  
If specified, the function will return the resulting HMAC instead. HMAC is keyed hashing for message authentication, or simply a message digest that depends on the specified key. Not all algorithms supported in mhash can be used in HMAC mode.

# Return Values

Returns the resulting hash (also called digest) or HMAC as a string, or `false` on error.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | This function has been deprecated. Use the [`hash_*()` functions](#ref.hash) instead. |
| 8.0.0 | `key` is now nullable. |
