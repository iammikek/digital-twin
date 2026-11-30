<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/addsortfield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::addSortField

Used to control how the results should be sorted

# Description

    SolrQuery SolrQuery::addSortField(string $field, [int $order = SolrQuery::ORDER_DESC])

Used to control how the results should be sorted.

# Parameters

`field`  
The name of the field

`order`  
The sort direction. This should be either SolrQuery::ORDER_ASC or SolrQuery::ORDER_DESC.

# Return Values

Returns the current SolrQuery object.
