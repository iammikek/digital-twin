<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/getfacetoffset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::getFacetOffset

Returns an offset into the list of constraints to be used for pagination

# Description

    int SolrQuery::getFacetOffset([string $field_override])

Returns an offset into the list of constraints to be used for pagination. Accepts an optional field override

# Parameters

`field_override`  
The name of the field to override for.

# Return Values

Returns an integer on success and `null` if not set
