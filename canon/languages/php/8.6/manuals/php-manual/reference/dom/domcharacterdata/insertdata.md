<!-- Source: PHP Documentation, php/doc-en, reference/dom/domcharacterdata/insertdata.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMCharacterData::insertData

Insert a string at the specified UTF-8 codepoint offset

# Description

    bool DOMCharacterData::insertData(int $offset, string $data)

Inserts string `data` at position `offset`.

# Parameters

`offset`  
The character offset at which to insert.

`data`  
The string to insert.

# Return Values

# Errors/Exceptions

May throw a DOMException with the following error codes:

`DOM_INDEX_SIZE_ERR`  
Raised if `offset` is negative or greater than the number of UTF-8 codepoints in data.

# See Also

DOMCharacterData::appendData, DOMCharacterData::deleteData, DOMCharacterData::replaceData, DOMCharacterData::substringData
