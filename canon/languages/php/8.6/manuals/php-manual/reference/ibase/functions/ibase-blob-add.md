<!-- Source: PHP Documentation, php/doc-en, reference/ibase/functions/ibase-blob-add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ibase_blob_add

Add data into a newly created blob

# Description

    void ibase_blob_add(resource $blob_handle, string $data)

`ibase_blob_add` adds data into a blob created with `ibase_blob_create`.

# Parameters

`blob_handle`  
A blob handle opened with `ibase_blob_create`.

`data`  
The data to be added.

# Return Values

# See Also

ibase_blob_cancel

ibase_blob_close

ibase_blob_create

ibase_blob_import
