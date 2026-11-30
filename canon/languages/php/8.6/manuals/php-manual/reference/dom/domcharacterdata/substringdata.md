<!-- Source: PHP Documentation, php/doc-en, reference/dom/domcharacterdata/substringdata.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMCharacterData::substringData

Extracts a range of data from the character data

# Description

    string DOMCharacterData::substringData(int $offset, int $count)

Returns the specified substring.

# Parameters

`offset`  
Start offset of substring to extract.

`count`  
The number of characters to extract.

# Return Values

The specified substring. If the sum of `offset` and `count` exceeds the length, then all UTF-8 codepoints to the end of the data are returned.

# Errors/Exceptions

May throw a DOMException with the following error codes:

`DOM_INDEX_SIZE_ERR`  
Raised if `offset` is negative or greater than the number of UTF-8 codepoints in data, or if `count` is negative.

# See Also

DOMCharacterData::appendData, DOMCharacterData::deleteData, DOMCharacterData::insertData, DOMCharacterData::replaceData
