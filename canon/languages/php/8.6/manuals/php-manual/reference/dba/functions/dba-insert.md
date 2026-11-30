<!-- Source: PHP Documentation, php/doc-en, reference/dba/functions/dba-insert.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dba_insert

Insert entry

# Description

    bool dba_insert(string $key, string $value, Dba\Connection $dba)

`dba_insert` inserts the entry described with `key` and `value` into the database.

# Parameters

`key`  
The key of the entry to be inserted. If this key already exists in the database, this function fails. Use `dba_replace` if you need to replace an existing key.

The `inifile` and `cdb_make` handlers are the exception: they add another entry with the same key and return `true`. With `inifile`, use the `skip` parameter of `dba_fetch` to read it.

`value`  
The value to be inserted.

`dba`  

# Return Values

# Errors/Exceptions

If `dba` was opened read-only (mode `r`), an `E_WARNING` is raised and `false` is returned.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

dba_exists

dba_delete

dba_fetch

dba_replace
