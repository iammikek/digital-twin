<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/gettermssort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::getTermsSort

Returns an integer indicating how terms are sorted

# Description

    int SolrQuery::getTermsSort()

SolrQuery::TERMS_SORT_INDEX indicates that the terms are returned by index order. SolrQuery::TERMS_SORT_COUNT implies that the terms are sorted by term frequency (highest count first)

# Parameters

# Return Values

Returns an integer on success and `null` if not set.
