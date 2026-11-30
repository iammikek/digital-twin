<!-- Source: PHP Documentation, php/doc-en, reference/dba/functions/dba-key-split.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dba_key_split

Splits a key in string representation into array representation

# Description

    array dba_key_split(string $key)

`dba_key_split` splits a key (string representation) into an array representation.

# Parameters

`key`  
The key in string representation.

# Return Values

Returns an array of the form `array(0 => group, 1 => value_name)`. This function will return `false` if `key` is `null` or `false`.

# Changelog

| Version | Description                                           |
|---------|-------------------------------------------------------|
| 8.4.0   | Passing `null` or `false` to `key` is now deprecated. |

# See Also

dba_firstkey

dba_nextkey

dba_fetch
