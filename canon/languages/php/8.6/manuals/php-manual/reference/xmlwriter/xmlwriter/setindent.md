<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/setindent.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::setIndent

xmlwriter_set_indent

Toggle indentation on/off

# Description

    bool XMLWriter::setIndent(bool $enable)

    bool xmlwriter_set_indent(XMLWriter $writer, bool $enable)

Toggles indentation on or off.

# Parameters

`enable`  
Whether indentation is enabled.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div id="xmlwriter-set-indent.example.mixed-content" class="example">

<div class="title">

XMLWriter::setIndent and mixed Content

</div>

Enabling indentation is not suitable for mixed content, because the indent string is also inserted before inline elements.

```
<?php
$writer = new XMLWriter();
$writer->openMemory();
$writer->setIndent(true);
$writer->startDocument();
$writer->startElement('p');
$writer->text('before');
$writer->writeElement('a', 'element');
$writer->text('after');
$writer->endElement();
$writer->endDocument();
echo $writer->outputMemory();
?>

   
```

    <?xml version="1.0"?>
    <p>before <a>element</a>
    after</p>

       

</div>

# Notes

> [!NOTE]
> The indent is reset when an xmlwriter is opened.

# See Also

XMLWriter::setIndentString
