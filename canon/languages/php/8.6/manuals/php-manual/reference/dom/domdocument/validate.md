<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/validate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::validate

Validates the document based on its DTD

# Description

    bool DOMDocument::validate()

Validates the document based on its DTD.

You can also use the `validateOnParse` property of `DOMDocument` to make a DTD validation.

# Parameters

# Return Values

If the document has no DTD attached, this method will return `false`.

# Examples

<div class="example">

<div class="title">

Example of DTD validation

</div>

```
<?php
$dom = new DOMDocument;
$dom->load('examples/book.xml');
if ($dom->validate()) {
    echo "This document is valid!\n";
}
?>

    
```

You can also validate your XML file while loading it:

```
<?php
$dom = new DOMDocument;
$dom->validateOnParse = true;
$dom->load('examples/book.xml');
?>

    
```

</div>

# See Also

DOMDocument::schemaValidate, DOMDocument::schemaValidateSource, DOMDocument::relaxNGValidate, DOMDocument::relaxNGValidateSource
