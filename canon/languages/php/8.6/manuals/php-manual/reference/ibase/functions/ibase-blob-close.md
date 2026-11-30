<!-- Source: PHP Documentation, php/doc-en, reference/ibase/functions/ibase-blob-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ibase_blob_close

Close blob

# Description

    mixed ibase_blob_close(resource $blob_handle)

This function closes a BLOB that has either been opened for reading by `ibase_blob_open` or has been opened for writing by `ibase_blob_create`.

# Parameters

`blob_handle`  
A BLOB handle opened with `ibase_blob_create` or `ibase_blob_open`.

# Return Values

If the BLOB was being read, this function returns `true` on success, if the BLOB was being written to, this function returns a string containing the BLOB id that has been assigned to it by the database. On failure, this function returns `false`.

# See Also

ibase_blob_cancel

ibase_blob_open
