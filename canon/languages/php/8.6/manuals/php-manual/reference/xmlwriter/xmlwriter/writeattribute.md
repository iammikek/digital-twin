<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/writeattribute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::writeAttribute

xmlwriter_write_attribute

Write full attribute

# Description

    bool XMLWriter::writeAttribute(string $name, string $value)

    bool xmlwriter_write_attribute(XMLWriter $writer, string $name, string $value)

Writes a full attribute.

# Parameters

`name`  
The name of the attribute.

`value`  
The value of the attribute.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div id="xmlwriter-write-attribute.example.intermix" class="example">

<div class="title">

Intermixing Sub-elements and Attributes

</div>

If writing sub-elements and attributes is intermixed, any attempt to write attributes after the first sub-element will fail and return false.

```
<?php
$xml = new XMLWriter();
$xml->openMemory();

$xml->startElement('element');
$xml->writeAttribute('attr1', '0');
$xml->writeElement('subelem', '0');
var_dump($xml->writeAttribute('attr2', '0'));
$xml->endElement();

echo $xml->flush();
?>

   
```

    bool(false)
    <element attr1="0"><subelem>0</subelem></element>

       

</div>

# See Also

XMLWriter::writeAttributeNs, XMLWriter::startAttribute, XMLWriter::startAttributeNs, XMLWriter::endAttribute
