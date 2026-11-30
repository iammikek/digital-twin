<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/startdocument.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::startDocument

xmlwriter_start_document

Create document tag

# Description

    bool XMLWriter::startDocument([string $version = "1.0"], [string $encoding = null], [string $standalone = null])

    bool xmlwriter_start_document(XMLWriter $writer, [string $version = "1.0"], [string $encoding = null], [string $standalone = null])

Starts a document.

# Parameters

`version`  
The version number of the document as part of the XML declaration.

`encoding`  
The encoding of the document as part of the XML declaration.

`standalone`  
`yes` or `no`.

# Return Values

# Errors/Exceptions

Passing an `encoding` containing null bytes will throw a ValueError.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Passing an `encoding` containing null bytes will now throw a ValueError. |

# See Also

XMLWriter::endDocument
