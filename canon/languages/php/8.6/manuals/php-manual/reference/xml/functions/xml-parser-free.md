<!-- Source: PHP Documentation, php/doc-en, reference/xml/functions/xml-parser-free.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xml_parser_free

Free an XML parser

# Description

    bool xml_parser_free(XMLParser $parser)

Frees the given XML `parser`.

> [!CAUTION]
> In addition to calling `xml_parser_free` when the parsing is finished, prior to PHP 8.0.0, it was necessary to also explicitly unset the reference to `parser` to avoid memory leaks, if the parser resource is referenced from an object, and this object references that parser resource.

# Parameters

`parser`  
A reference to the XML parser to free.

# Return Values

# Changelog

| Version | Description                        |
|---------|------------------------------------|
| 8.5.0   | This function has been deprecated. |
