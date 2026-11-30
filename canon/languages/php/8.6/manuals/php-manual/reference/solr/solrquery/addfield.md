<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/addfield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::addField

Specifies which fields to return in the result

# Description

    SolrQuery SolrQuery::addField(string $field)

This method is used to used to specify a set of fields to return, thereby restricting the amount of data returned in the response.

It should be called multiple time, once for each field name.

# Parameters

`field`  
The name of the field

# Return Values

Returns the current SolrQuery object
