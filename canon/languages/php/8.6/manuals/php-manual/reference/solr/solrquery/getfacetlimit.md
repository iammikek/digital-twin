<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/getfacetlimit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::getFacetLimit

Returns the maximum number of constraint counts that should be returned for the facet fields

# Description

    int SolrQuery::getFacetLimit([string $field_override])

Returns the maximum number of constraint counts that should be returned for the facet fields. This method accepts an optional field override

# Parameters

`field_override`  
The name of the field to override for

# Return Values

Returns an integer on success and `null` if not set
