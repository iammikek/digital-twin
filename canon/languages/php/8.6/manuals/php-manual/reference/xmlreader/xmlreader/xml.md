<!-- Source: PHP Documentation, php/doc-en, reference/xmlreader/xmlreader/xml.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLReader::XML

Set the data containing the XML to parse

# Description

    XMLReader XMLReader::XML(string $source, [string $encoding = null], [int $flags = 0])

    bool XMLReader::XML(string $source, [string $encoding = null], [int $flags = 0])

Set the data containing the XML to parse.

# Parameters

`source`  
String containing the XML to be parsed.

`encoding`  
The document encoding or `null`.

`flags`  
A bitmask of the [LIBXML\_\*](#libxml.constants) constants.

# Return Values

If called statically, returns an `XMLReader`.

# Errors/Exceptions

- Passing an invalid `encoding` will throw a ValueError.

- This method may be called statically, but prior to PHP 8.0.0, will issue an `E_DEPRECATED` error in this case.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Passing an invalid `encoding` will now throw a ValueError. |
| 8.0.0 | XMLReader::XML is now declared as static method, but can still be called on an `XMLReader` instance. |

# See Also

XMLReader::open, XMLReader::close
