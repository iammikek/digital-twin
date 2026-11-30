<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/getfacetmincount.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::getFacetMinCount

Returns the minimum counts for facet fields should be included in the response

# Description

    int SolrQuery::getFacetMinCount([string $field_override])

Returns the minimum counts for facet fields should be included in the response. It accepts an optional field override

# Parameters

`field_override`  
The name of the field

# Return Values

Returns an integer on success and `null` if not set
