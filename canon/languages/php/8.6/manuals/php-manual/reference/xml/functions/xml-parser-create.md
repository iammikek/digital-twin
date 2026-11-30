<!-- Source: PHP Documentation, php/doc-en, reference/xml/functions/xml-parser-create.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xml_parser_create

Create an XML parser

# Description

    XMLParser xml_parser_create([string $encoding = null])

`xml_parser_create` creates a new XML parser and returns a `XMLParser` instance to be used by the other XML functions.

# Parameters

`encoding`  
The input encoding is automatically detected, so that the `encoding` parameter specifies only the output encoding. If empty string is passed, the parser attempts to identify which encoding the document is encoded in by looking at the heading 3 or 4 bytes. The default output charset is UTF-8. The supported encodings are `ISO-8859-1`, `UTF-8` and `US-ASCII`.

# Return Values

Returns a new `XMLParser` instance.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function returns an `XMLParser` instance now; previously, a `resource` was returned, . |
| 8.0.0 | `encoding` is nullable now. |

# See Also

`xml_parser_create_ns`
