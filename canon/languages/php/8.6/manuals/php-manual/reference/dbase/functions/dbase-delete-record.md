<!-- Source: PHP Documentation, php/doc-en, reference/dbase/functions/dbase-delete-record.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dbase_delete_record

Deletes a record from a database

# Description

    bool dbase_delete_record(resource $database, int $number)

Marks the given record to be deleted from the database.

> [!NOTE]
> To actually remove the record from the database, you must also call `dbase_pack`.

# Parameters

`database`  
The database resource, returned by `dbase_open` or `dbase_create`.

`number`  
An integer which spans from 1 to the number of records in the database (as returned by `dbase_numrecords`).

# Return Values

# Changelog

| Version          | Description                                         |
|------------------|-----------------------------------------------------|
| PECL dbase 7.0.0 | `database` is now a `resource` instead of an `int`. |

# See Also

`dbase_add_record`, `dbase_replace_record`
