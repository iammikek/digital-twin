<!-- Source: PHP Documentation, php/doc-en, reference/dba/functions/dba-optimize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dba_optimize

Optimize database

# Description

    bool dba_optimize(Dba\Connection $dba)

`dba_optimize` optimizes the underlying database.

# Parameters

`dba`  

# Return Values

# Errors/Exceptions

If `dba` was opened read-only (mode `r`), an `E_WARNING` is raised and `false` is returned.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

dba_sync
