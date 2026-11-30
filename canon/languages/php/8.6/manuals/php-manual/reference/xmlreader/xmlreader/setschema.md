<!-- Source: PHP Documentation, php/doc-en, reference/xmlreader/xmlreader/setschema.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLReader::setSchema

Validate document against XSD

# Description

    bool XMLReader::setSchema(string $filename)

Use W3C XSD schema to validate the document as it is processed. Activation is only possible before the first Read().

# Parameters

`filename`  
The filename of the XSD schema.

# Return Values

# Errors/Exceptions

Issues `E_WARNING` if libxml was built without schema support, the schema contains errors or if `XMLReader::read` has already been called.

# Notes

# See Also

XMLReader::setRelaxNGSchema, XMLReader::setRelaxNGSchemaSource, XMLReader::isValid
