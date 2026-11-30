<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/writedtd.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::writeDtd

xmlwriter_write_dtd

Write full DTD tag

# Description

    bool XMLWriter::writeDtd(string $name, [string $publicId = null], [string $systemId = null], [string $content = null])

    bool xmlwriter_write_dtd(XMLWriter $writer, string $name, [string $publicId = null], [string $systemId = null], [string $content = null])

Writes a full DTD.

# Parameters

`name`  
The DTD name.

`publicId`  
The external subset public identifier.

`systemId`  
The external subset system identifier.

`content`  
The content of the DTD.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# See Also

XMLWriter::startDtd, XMLWriter::endDtd
