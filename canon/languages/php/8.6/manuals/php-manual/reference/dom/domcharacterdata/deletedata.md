<!-- Source: PHP Documentation, php/doc-en, reference/dom/domcharacterdata/deletedata.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMCharacterData::deleteData

Remove a range of characters from the character data

# Description

    bool DOMCharacterData::deleteData(int $offset, int $count)

Deletes `count` characters starting from position `offset`.

# Parameters

`offset`  
The offset from which to start removing.

`count`  
The number of characters to delete. If the sum of `offset` and `count` exceeds the length, then all characters to the end of the data are deleted.

# Return Values

# Errors/Exceptions

May throw a DOMException with the following error codes:

`DOM_INDEX_SIZE_ERR`  
Raised if `offset` is negative or greater than the number of UTF-8 codepoints in data, or if `count` is negative.

# See Also

DOMCharacterData::appendData, DOMCharacterData::insertData, DOMCharacterData::replaceData, DOMCharacterData::substringData
