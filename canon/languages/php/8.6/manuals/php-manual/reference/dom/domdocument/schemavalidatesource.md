<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/schemavalidatesource.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::schemaValidateSource

Validates a document based on a schema

# Description

    bool DOMDocument::schemaValidateSource(string $source, [int $flags = 0])

Validates a document based on a schema defined in the given string.

# Parameters

`source`  
A string containing the schema.

`flags`  
A bitmask of Libxml schema validation flags. Currently the only supported value is [LIBXML_SCHEMA_CREATE](#libxml.constants). Available since Libxml 2.6.14.

# Return Values

# See Also

DOMDocument::schemaValidate, DOMDocument::relaxNGValidate, DOMDocument::relaxNGValidateSource, DOMDocument::validate
