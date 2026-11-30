<!-- Source: PHP Documentation, php/doc-en, reference/xmlreader/xmlreader/isvalid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLReader::isValid

Indicates if the parsed document is valid

# Description

    bool XMLReader::isValid()

Returns a boolean indicating if the document being parsed is currently valid according to the DTD, or an XML or RelaxNG schema. If there is no schema, and the DTD validation option is not provided, this method will return `false`.

# Parameters

# Return Values

Returns `true` when the document is valid or `false` otherwise.

# Examples

<div class="example">

<div class="title">

Validating XML

</div>

```
<?php
$xml = XMLReader::open('examples/book-simple.xml');

// The validate parser option must be enabled for 
// this method to work properly
$xml->setParserProperty(XMLReader::VALIDATE, true);

var_dump($xml->isValid());
?>

    
```

</div>

# Notes

> [!NOTE]
> This checks the current node, not the entire document.

# See Also

XMLReader::setParserProperty, XMLReader::setRelaxNGSchema, XMLReader::setRelaxNGSchemaSource, XMLReader::setSchema
