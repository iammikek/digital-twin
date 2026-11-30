<!-- Source: PHP Documentation, php/doc-en, reference/xmlreader/xmlreader/fromstream.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLReader::fromStream

Creates an

XMLReader

from a stream to read from

# Description

    static XMLReader::fromStream(resource $stream, [string $encoding = null], [int $flags = 0], [string $documentUri = null])

Creates an `XMLReader` from a stream to read from.

# Parameters

`stream`  
The stream to read the XML from.

`encoding`  
The document encoding or `null`.

`flags`  
A bitmask of the `LIBXML_*` constants.

`documentUri`  
Optional document base URI.

# Return Values

Returns an `XMLReader`.

# Errors/Exceptions

- Passing an invalid `encoding` will throw a ValueError.

- Passing a resource that is not a stream to `stream` will throw a TypeError.

# See Also

XMLReader::fromString

XMLReader::fromUri
