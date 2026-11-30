<!-- Source: PHP Documentation, php/doc-en, reference/ibase/functions/ibase-blob-cancel.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ibase_blob_cancel

Cancel creating blob

# Description

    bool ibase_blob_cancel(resource $blob_handle)

This function will discard a BLOB if it has not yet been closed by `ibase_blob_close`.

# Parameters

`blob_handle`  
A BLOB handle opened with `ibase_blob_create`.

# Return Values

# See Also

ibase_blob_close

ibase_blob_create

ibase_blob_import
