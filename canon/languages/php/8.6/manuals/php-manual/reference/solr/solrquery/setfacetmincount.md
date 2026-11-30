<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/setfacetmincount.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setFacetMinCount

Maps to facet.mincount

# Description

    SolrQuery SolrQuery::setFacetMinCount(int $mincount, [string $field_override])

Sets the minimum counts for facet fields that should be included in the response

# Parameters

`mincount`  
The minimum count

`field_override`  
The name of the field.

# Return Values

Returns the current SolrQuery object, if the return value is used.
