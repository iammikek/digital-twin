<!-- Source: PHP Documentation, php/doc-en, reference/dba/functions/dba-delete.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dba_delete

Delete DBA entry specified by key

# Description

    bool dba_delete(string $key, Dba\Connection $dba)

`dba_delete` deletes the specified entry from the database.

# Parameters

`key`  
The key of the entry which is deleted.

`dba`  

# Return Values

# Errors/Exceptions

If `dba` was opened read-only (mode `r`), an `E_WARNING` is raised and `false` is returned.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

dba_exists

dba_fetch

dba_insert

dba_replace
