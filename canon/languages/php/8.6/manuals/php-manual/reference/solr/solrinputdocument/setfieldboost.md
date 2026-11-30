<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrinputdocument/setfieldboost.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrInputDocument::setFieldBoost

Sets the index-time boost value for a field

# Description

    bool SolrInputDocument::setFieldBoost(string $fieldName, float $fieldBoostValue)

Sets the index-time boost value for a field. This replaces the current boost value for this field.

# Parameters

`fieldName`  
The name of the field.

`fieldBoostValue`  
The index time boost value.

# Return Values
