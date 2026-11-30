<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/getfacetdatestart.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::getFacetDateStart

Returns the lower bound for the first date range for all date faceting on this field

# Description

    string SolrQuery::getFacetDateStart([string $field_override])

Returns the lower bound for the first date range for all date faceting on this field. Accepts an optional field override

# Parameters

`field_override`  
The name of the field

# Return Values

Returns a string on success and `null` if not set
