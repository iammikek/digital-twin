<!-- Source: PHP Documentation, php/doc-en, reference/dba/functions/dba-firstkey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dba_firstkey

Fetch first key

# Description

    string dba_firstkey(Dba\Connection $dba)

`dba_firstkey` returns the first key of the database and resets the internal key pointer. This permits a linear search through the whole database.

# Parameters

`dba`  

# Return Values

Returns the key on success.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

dba_nextkey

dba_key_split

Example 2 in the

DBA examples
