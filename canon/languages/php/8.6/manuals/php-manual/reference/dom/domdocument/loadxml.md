<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/loadxml.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::loadXML

Load XML from a string

# Description

    bool DOMDocument::loadXML(string $source, [int $options = 0])

Loads an XML document from a string.

# Parameters

`source`  
The string containing the XML.

`options`  
[Bitwise `OR`](#language.operators.bitwise) of the [libxml option constants](#libxml.constants).

# Return Values

# Errors/Exceptions

Throws a ValueError if `source` is an empty string.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | This function now has a tentative `bool` return type. |
| 8.0.0 | Passing an empty string as `source` now throws a ValueError; previously, an `E_WARNING` was raised and `false` was returned. |
| 8.0.0 | Calling this function statically will now throw an `Error`. Previously, an `E_DEPRECATED` was raised. |

# Examples

<div class="example">

<div class="title">

Creating a Document

</div>

```
<?php
$doc = new DOMDocument();
$doc->loadXML('<root><node/></root>');
echo $doc->saveXML();
?>

    
```

</div>

# See Also

DOMDocument::load, DOMDocument::save, DOMDocument::saveXML
