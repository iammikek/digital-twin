<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/getfacetmissing.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::getFacetMissing

Returns the current state of the facet.missing parameter

# Description

    bool SolrQuery::getFacetMissing([string $field_override])

Returns the current state of the facet.missing parameter. This accepts an optional field override

# Parameters

`field_override`  
The name of the field

# Return Values

Returns a boolean on success and `null` if not set
