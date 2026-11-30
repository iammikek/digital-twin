<!-- Source: PHP Documentation, php/doc-en, reference/xmlreader/xmlreader/fromuri.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLReader::fromUri

Creates an

XMLReader

from a URI to read from

# Description

    static XMLReader::fromUri(string $uri, [string $encoding = null], [int $flags = 0])

Creates an `XMLReader` from a URI to read from.

# 

# Return Values

Returns an `XMLReader`.

# Errors/Exceptions

- Passing an invalid `encoding` will throw a ValueError.

# See Also

XMLReader::fromStream

XMLReader::fromString
