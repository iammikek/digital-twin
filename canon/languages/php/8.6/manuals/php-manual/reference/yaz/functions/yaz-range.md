<!-- Source: PHP Documentation, php/doc-en, reference/yaz/functions/yaz-range.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

yaz_range

Specifies a range of records to retrieve

# Description

    void yaz_range(resource $id, int $start, int $number)

Specifies a range of records to retrieve.

This function should be called before `yaz_search` or `yaz_present`.

# Parameters

`id`  
The connection resource returned by `yaz_connect`.

`start`  
Specifies the position of the first record to be retrieved. The records numbers goes from 1 to `yaz_hits`.

`number`  
Specifies the number of records to be retrieved.

# Return Values
