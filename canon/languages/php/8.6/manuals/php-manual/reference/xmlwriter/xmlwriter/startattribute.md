<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/startattribute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::startAttribute

xmlwriter_start_attribute

Create start attribute

# Description

    bool XMLWriter::startAttribute(string $name)

    bool xmlwriter_start_attribute(XMLWriter $writer, string $name)

Starts an attribute.

# Parameters

`name`  
The attribute name.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div id="xmlwriter-start-attribute.example.basic" class="example">

<div class="title">

Basic XMLWriter::startAttribute Usage

</div>

```
<?php
$writer = new XMLWriter;
$writer->openURI('php://output');
$writer->startDocument('1.0', 'UTF-8');
$writer->startElement('element');
$writer->startAttribute('attribute');
$writer->text('value');
$writer->endAttribute();
$writer->endElement();
$writer->endDocument();

   
```

    <?xml version="1.0" encoding="UTF-8"?>
    <element attribute="value"/>

       

</div>

# See Also

XMLWriter::startAttributeNs, XMLWriter::endAttribute, XMLWriter::writeAttribute, XMLWriter::writeAttributeNs
