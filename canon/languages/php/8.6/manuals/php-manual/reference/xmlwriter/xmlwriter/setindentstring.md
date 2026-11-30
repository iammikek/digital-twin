<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/setindentstring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::setIndentString

xmlwriter_set_indent_string

Set string used for indenting

# Description

    bool XMLWriter::setIndentString(string $indentation)

    bool xmlwriter_set_indent_string(XMLWriter $writer, string $indentation)

Sets the string which will be used to indent each element/attribute of the resulting xml.

# Parameters

`indentation`  
The indentation string.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Notes

> [!NOTE]
> The indent is reset when an xmlwriter is opened.

# See Also

XMLWriter::setIndent
