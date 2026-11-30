<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/setfacetsort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setFacetSort

Determines the ordering of the facet field constraints

# Description

    SolrQuery SolrQuery::setFacetSort(int $facetSort, [string $field_override])

Determines the ordering of the facet field constraints

# Parameters

`facetSort`  
Use SolrQuery::FACET_SORT_INDEX for sorting by index order or SolrQuery::FACET_SORT_COUNT for sorting by count.

`field_override`  
The name of the field.

# Return Values

Returns the current SolrQuery object, if the return value is used.
