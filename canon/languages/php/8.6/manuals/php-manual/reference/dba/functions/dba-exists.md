<!-- Source: PHP Documentation, php/doc-en, reference/dba/functions/dba-exists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dba_exists

Check whether key exists

# Description

    bool dba_exists(string $key, Dba\Connection $dba)

`dba_exists` checks whether the specified `key` exists in the database.

# Parameters

`key`  
The key the check is performed for.

`dba`  

# Return Values

Returns `true` if the key exists, `false` otherwise.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

dba_delete

dba_fetch

dba_insert

dba_replace
