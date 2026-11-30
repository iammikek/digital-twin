<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrinputdocument/getfield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrInputDocument::getField

Retrieves a field by name

# Description

    SolrDocumentField SolrInputDocument::getField(string $fieldName)

Retrieves a field in the document.

# Parameters

`fieldName`  
The name of the field.

# Return Values

Returns a SolrDocumentField object on success and `false` on failure.
