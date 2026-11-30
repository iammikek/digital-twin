<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/writecdata.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::writeCdata

xmlwriter_write_cdata

Write full CDATA tag

# Description

    bool XMLWriter::writeCdata(string $content)

    bool xmlwriter_write_cdata(XMLWriter $writer, string $content)

Writes a full CDATA.

# Parameters

`content`  
The contents of the CDATA.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div id="xmlwriter-write-cdata.example.basic" class="example">

<div class="title">

Basic `xmlwriter_write_cdata` Usage

</div>

```
<?php
// set up the document
$xml = new XmlWriter();
$xml->openMemory();
$xml->setIndent(true);
$xml->startDocument('1.0', 'UTF-8');
$xml->startElement('mydoc');
$xml->startElement('myele');

// CData output
$xml->startElement('mycdataelement');
$xml->writeCData("text for inclusion as CData");
$xml->endElement();

// end the document and output
$xml->endElement();
$xml->endElement();
echo $xml->outputMemory(true);
?>

   
```

    <?xml version="1.0" encoding="UTF-8"?>
    <mydoc>
     <myele>
      <mycdataelement><![CDATA[text for inclusion as CData]]></mycdataelement>
     </myele>
    </mydoc>

       

</div>

# See Also

XMLWriter::startCdata, XMLWriter::endCdata
