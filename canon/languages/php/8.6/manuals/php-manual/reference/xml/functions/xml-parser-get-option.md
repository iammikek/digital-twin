<!-- Source: PHP Documentation, php/doc-en, reference/xml/functions/xml-parser-get-option.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xml_parser_get_option

Get options from an XML parser

# Description

    string xml_parser_get_option(XMLParser $parser, int $option)

Gets an option value from an XML parser.

# Parameters

`parser`  
A reference to the XML parser to get an option from.

`option`  
Which option to fetch. `XML_OPTION_CASE_FOLDING`, `XML_OPTION_PARSE_HUGE`, `XML_OPTION_SKIP_TAGSTART`, `XML_OPTION_SKIP_WHITE` and `XML_OPTION_TARGET_ENCODING` are available. See `xml_parser_set_option` for their description.

# Return Values

Returns the option's value.

# Errors/Exceptions

Throws a `ValueError` when an invalid value is passed to `option`.

Prior to PHP 8.0.0, passing an invalid value to `option` generated a `E_WARNING` as well as making the function return `false`.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | The function now returns a boolean for boolean options. |
| 8.0.0 | A `ValueError` is now thrown if `option` is invalid. |
| 7.1.24, 7.2.12, 7.3.0 | `options` now supports `XML_OPTION_SKIP_TAGSTART` and `XML_OPTION_SKIP_WHITE`. |
