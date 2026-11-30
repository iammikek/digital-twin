<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrinputdocument/addfield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrInputDocument::addField

Adds a field to the document

# Description

    bool SolrInputDocument::addField(string $fieldName, string $fieldValue, [float $fieldBoostValue = 0.0])

For multi-value fields, if a valid boost value is specified, the specified value will be multiplied by the current boost value for this field.

# Parameters

`fieldName`  
The name of the field

`fieldValue`  
The value for the field.

`fieldBoostValue`  
The index time boost for the field. Though this cannot be negative, you can still pass values less than 1.0 but they must be greater than zero.

# Return Values
