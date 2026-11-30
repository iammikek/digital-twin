<!-- Source: PHP Documentation, php/doc-en, reference/dbase/functions/dbase-get-record.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dbase_get_record

Gets a record from a database as an indexed array

# Description

    array dbase_get_record(resource $database, int $number)

Gets a record from a database as an indexed array.

# Parameters

`database`  
The database resource, returned by `dbase_open` or `dbase_create`.

`number`  
The index of the record between `1` and `dbase_numrecords($dbase_identifier)`.

# Return Values

An indexed array with the record. This array will also include an associative key named `deleted` which is set to 1 if the record has been marked for deletion (see `dbase_delete_record`).

On error, `dbase_get_record` will return `false`.

# Changelog

| Version          | Description                                         |
|------------------|-----------------------------------------------------|
| PECL dbase 7.0.0 | `database` is now a `resource` instead of an `int`. |

# See Also

`dbase_get_record_with_names`
