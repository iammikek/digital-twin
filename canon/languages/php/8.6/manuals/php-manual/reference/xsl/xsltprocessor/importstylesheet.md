<!-- Source: PHP Documentation, php/doc-en, reference/xsl/xsltprocessor/importstylesheet.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XSLTProcessor::importStylesheet

Import stylesheet

# Description

    bool XSLTProcessor::importStylesheet(object $stylesheet)

This method imports the stylesheet into the `XSLTProcessor` for transformations.

# Parameters

`stylesheet`  
The imported style sheet as a `Dom\Document`, `DOMDocument` or `SimpleXMLElement` object.

# Return Values

# Errors/Exceptions

Throws a TypeError if `stylesheet` is not an XML object.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Added support for `Dom\Document`. |
| 8.4.0 | Now throws a TypeError instead of a ValueError if `stylesheet` is not an XML object. |
