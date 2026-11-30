<!-- Source: PHP Documentation, php/doc-en, reference/ibase/functions/fbird-blob-cancel.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fbird_blob_cancel

Cancel creating blob

# Description

    bool fbird_blob_cancel(resource $blob_handle)

This function will discard a BLOB if it has not yet been closed by `fbird_blob_close`.

# Parameters

`blob_handle`  
A BLOB handle opened with `fbird_blob_create`.

# Return Values

# See Also

fbird_blob_close

fbird_blob_create

fbird_blob_import
