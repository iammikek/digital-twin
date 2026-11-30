<!-- Source: PHP Documentation, php/doc-en, reference/xmlwriter/xmlwriter/startdtd.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLWriter::startDtd

xmlwriter_start_dtd

Create start DTD tag

# Description

    bool XMLWriter::startDtd(string $qualifiedName, [string $publicId = null], [string $systemId = null])

    bool xmlwriter_start_dtd(XMLWriter $writer, string $qualifiedName, [string $publicId = null], [string $systemId = null])

Starts a DTD.

# Parameters

`qualifiedName`  
The qualified name of the document type to create.

`publicId`  
The external subset public identifier.

`systemId`  
The external subset system identifier.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# See Also

XMLWriter::endDtd, XMLWriter::writeDtd
