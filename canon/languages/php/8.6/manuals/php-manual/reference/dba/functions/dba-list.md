<!-- Source: PHP Documentation, php/doc-en, reference/dba/functions/dba-list.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dba_list

List all open database files

# Description

    array dba_list()

`dba_list` list all open database files.

# Parameters

# Return Values

An associative array, in the form `id => filename`, where `id` is the object ID of the `Dba\Connection` instance, as returned by `spl_object_id`.

# Changelog

| Version | Description |
|----|----|
| 8.4.2 | The keys of the returned array are now object IDs of `Dba\Connection` instances. |
| 8.4.0 | The keys of the returned array are now sequential, zero-based indexes instead of resource IDs. |
