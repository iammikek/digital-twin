<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdocument/fieldexists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDocument::fieldExists

Checks if a field exists in the document

# Description

    bool SolrDocument::fieldExists(string $fieldName)

Checks if the requested field as a valid fieldname in the document.

# Parameters

`fieldName`  
The name of the field.

# Return Values

Returns `true` if the field is present and `false` if it does not.
