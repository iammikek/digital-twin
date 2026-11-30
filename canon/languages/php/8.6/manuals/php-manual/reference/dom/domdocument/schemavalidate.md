<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/schemavalidate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::schemaValidate

Validates a document based on a schema. Only XML Schema 1.0 is supported.

# Description

    bool DOMDocument::schemaValidate(string $filename, [int $flags = 0])

Validates a document based on the given schema file.

# Parameters

`filename`  
The path to the schema.

`flags`  
A bitmask of Libxml schema validation flags. Currently the only supported value is [LIBXML_SCHEMA_CREATE](#libxml.constants). Available since Libxml 2.6.14.

# Return Values

# See Also

DOMDocument::schemaValidateSource, DOMDocument::relaxNGValidate, DOMDocument::relaxNGValidateSource, DOMDocument::validate
