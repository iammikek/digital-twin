<!-- Source: PHP Documentation, php/doc-en, reference/yaz/functions/yaz-present.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

yaz_present

Prepares for retrieval (Z39.50 present)

# Description

    bool yaz_present(resource $id)

This function prepares for retrieval of records after a successful search.

The `yaz_range` function should be called prior to this function to specify the range of records to be retrieved.

# Parameters

`id`  
The connection resource returned by `yaz_connect`.

# Return Values
