<!-- Source: PHP Documentation, php/doc-en, reference/dba/functions/dba-replace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dba_replace

Replace or insert entry

# Description

    bool dba_replace(string $key, string $value, Dba\Connection $dba)

`dba_replace` replaces or inserts the entry described with `key` and `value` into the database specified by `dba`.

# Parameters

`key`  
The key of the entry to be replaced.

`value`  
The value to be replaced.

`dba`  

# Return Values

The `cdb_make` handler cannot replace entries, so with it this function always returns `false`.

# Errors/Exceptions

If `dba` was opened read-only (mode `r`), an `E_WARNING` is raised and `false` is returned.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

dba_exists

dba_delete

dba_fetch

dba_insert
