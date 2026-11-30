<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/setfacetlimit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setFacetLimit

Maps to facet.limit

# Description

    SolrQuery SolrQuery::setFacetLimit(int $limit, [string $field_override])

Maps to facet.limit. Sets the maximum number of constraint counts that should be returned for the facet fields.

# Parameters

`limit`  
The maximum number of constraint counts

`field_override`  
The name of the field.

# Return Values

Returns the current SolrQuery object, if the return value is used.
