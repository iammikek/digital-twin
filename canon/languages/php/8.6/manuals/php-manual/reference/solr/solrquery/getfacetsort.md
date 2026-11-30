<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/getfacetsort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::getFacetSort

Returns the facet sort type

# Description

    int SolrQuery::getFacetSort([string $field_override])

Returns an integer (SolrQuery::FACET_SORT_INDEX or SolrQuery::FACET_SORT_COUNT)

# Parameters

`field_override`  
The name of the field

# Return Values

Returns an integer (SolrQuery::FACET_SORT_INDEX or SolrQuery::FACET_SORT_COUNT) on success or `null` if not set.
