<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/settermslimit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setTermsLimit

Sets the maximum number of terms to return

# Description

    SolrQuery SolrQuery::setTermsLimit(int $limit)

Sets the maximum number of terms to return

# Parameters

`limit`  
The maximum number of terms to return. All the terms will be returned if the limit is negative.

# Return Values

Returns the current SolrQuery object, if the return value is used.
