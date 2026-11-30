<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/setfacetenumcachemindefaultfrequency.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setFacetEnumCacheMinDefaultFrequency

Sets the minimum document frequency used for determining term count

# Description

    SolrQuery SolrQuery::setFacetEnumCacheMinDefaultFrequency(int $frequency, [string $field_override])

Sets the minimum document frequency used for determining term count

# Parameters

`value`  
The minimum frequency

`field_override`  
The name of the field.

# Return Values

Returns the current SolrQuery object, if the return value is used.
