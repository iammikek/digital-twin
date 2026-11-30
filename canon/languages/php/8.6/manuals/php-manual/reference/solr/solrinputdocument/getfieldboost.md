<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrinputdocument/getfieldboost.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrInputDocument::getFieldBoost

Retrieves the boost value for a particular field

# Description

    float SolrInputDocument::getFieldBoost(string $fieldName)

Retrieves the boost value for a particular field.

# Parameters

`fieldName`  
The name of the field.

# Return Values

Returns the boost value for the field or `false` if there was an error.
