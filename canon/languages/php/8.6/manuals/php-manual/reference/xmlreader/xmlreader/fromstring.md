<!-- Source: PHP Documentation, php/doc-en, reference/xmlreader/xmlreader/fromstring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLReader::fromString

Creates an

XMLReader

from an XML string

# Description

    static XMLReader::fromString(string $source, [string $encoding = null], [int $flags = 0])

Creates an `XMLReader` from an XML string.

# 

# Return Values

Returns an `XMLReader`.

# Errors/Exceptions

- Passing an invalid `encoding` will throw a ValueError.

# See Also

XMLReader::fromStream

XMLReader::fromUri
