<!-- Source: PHP Documentation, php/doc-en, reference/xml/functions/xml-get-current-column-number.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xml_get_current_column_number

Get current column number for an XML parser

# Description

    int xml_get_current_column_number(XMLParser $parser)

Gets the current column number of the given XML parser.

# Parameters

`parser`  
A reference to the XML parser to get column number from.

# Return Values

Returns which column on the current line (as given by `xml_get_current_line_number`) the parser is currently at.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`xml_get_current_byte_index`, `xml_get_current_line_number`
