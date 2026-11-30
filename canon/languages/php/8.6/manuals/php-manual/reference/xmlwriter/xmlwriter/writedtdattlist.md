<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/writedtdattlist.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::writeDtdAttlist

xmlwriter_write_dtd_attlist

Write full DTD AttList tag

# Description

    bool XMLWriter::writeDtdAttlist(string $name, string $content)

    bool xmlwriter_write_dtd_attlist(XMLWriter $writer, string $name, string $content)

Writes a DTD attribute list.

# Parameters

`name`  
The name of the DTD attribute list.

`content`  
The content of the DTD attribute list.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# See Also

XMLWriter::startDtdAttlist, XMLWriter::endDtdAttlist
