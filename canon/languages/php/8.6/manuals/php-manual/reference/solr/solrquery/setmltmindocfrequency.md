<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/setmltmindocfrequency.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setMltMinDocFrequency

Sets the mltMinDoc frequency

# Description

    SolrQuery SolrQuery::setMltMinDocFrequency(int $minDocFrequency)

The frequency at which words will be ignored which do not occur in at least this many docs.

# Parameters

`minDocFrequency`  
Sets the frequency at which words will be ignored which do not occur in at least this many docs.

# Return Values

Returns the current SolrQuery object, if the return value is used.
