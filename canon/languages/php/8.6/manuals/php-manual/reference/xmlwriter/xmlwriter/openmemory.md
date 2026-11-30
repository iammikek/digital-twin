<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/openmemory.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::openMemory

xmlwriter_open_memory

Create new xmlwriter using memory for string output

# Description

    bool XMLWriter::openMemory()

    XMLWriter xmlwriter_open_memory()

Creates a new `XMLWriter` using memory for string output.

# Parameters

# Return Values

:

: Returns a new `XMLWriter` for later use with the xmlwriter functions on success, .

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function returns now an `XMLWriter` instance on success. Previously, a `resource` has been returned in this case. |

# See Also

XMLWriter::openUri
