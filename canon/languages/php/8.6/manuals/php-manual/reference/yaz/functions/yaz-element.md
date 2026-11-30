<!-- Source: PHP Documentation, php/doc-en, reference/yaz/functions/yaz-element.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

yaz_element

Specifies Element-Set Name for retrieval

# Description

    bool yaz_element(resource $id, string $elementset)

This function sets the element set name for retrieval.

Call this function before `yaz_search` or `yaz_present` to specify the element set name for records to be retrieved.

> [!NOTE]
> If this function appears to have no effect, see the description of the `piggybacking` option in `yaz_connect`.

# Parameters

`id`  
The connection resource returned by `yaz_connect`.

`elementset`  
Most servers support `F` (for full records) and `B` (for brief records).

# Return Values
