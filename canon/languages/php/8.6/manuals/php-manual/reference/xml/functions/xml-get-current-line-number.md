<!-- Source: PHP Documentation, php/doc-en, reference/xml/functions/xml-get-current-line-number.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xml_get_current_line_number

Get current line number for an XML parser

# Description

    int xml_get_current_line_number(XMLParser $parser)

Gets the current line number for the given XML parser.

# Parameters

`parser`  
A reference to the XML parser to get line number from.

# Return Values

Returns which line the parser is currently at in its data buffer.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`xml_get_current_column_number`, `xml_get_current_byte_index`
