<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidy/isxml.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidy::isXml

tidy_is_xml

Indicates if the document is a generic (non HTML/XHTML) XML document

# Description

    bool tidy::isXml()

    bool tidy_is_xml(tidy $tidy)

Tells if the document is a generic (non HTML/XHTML) XML document.

# Parameters

`tidy`  

# Return Values

This function returns `true` if the specified tidy `tidy` is a generic XML document (non HTML/XHTML), or `false` otherwise.

> [!WARNING]
> This function is not yet implemented in the Tidylib itself, so it always return `false`.
