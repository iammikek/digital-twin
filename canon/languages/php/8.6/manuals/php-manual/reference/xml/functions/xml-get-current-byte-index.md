<!-- Source: PHP Documentation, php/doc-en, reference/xml/functions/xml-get-current-byte-index.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xml_get_current_byte_index

Get current byte index for an XML parser

# Description

    int xml_get_current_byte_index(XMLParser $parser)

Gets the current byte index of the given XML parser.

# Parameters

`parser`  
A reference to the XML parser to get byte index from.

# Return Values

Returns which byte index the parser is currently at in its data buffer (starting at 0).

# Changelog

| Version | Description |
|---------|-------------|

# Notes

> [!WARNING]
> This function returns byte index according to UTF-8 encoded text disregarding if input is in another encoding.

# See Also

`xml_get_current_column_number`, `xml_get_current_line_number`
