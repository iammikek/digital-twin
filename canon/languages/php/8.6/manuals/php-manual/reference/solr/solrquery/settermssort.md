<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/settermssort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setTermsSort

Specifies how to sort the returned terms

# Description

    SolrQuery SolrQuery::setTermsSort(int $sortType)

If SolrQuery::TERMS_SORT_COUNT, sorts the terms by the term frequency (highest count first). If SolrQuery::TERMS_SORT_INDEX, returns the terms in index order

# Parameters

`sortType`  
SolrQuery::TERMS_SORT_INDEX or SolrQuery::TERMS_SORT_COUNT

# Return Values

Returns the current SolrQuery object, if the return value is used.
