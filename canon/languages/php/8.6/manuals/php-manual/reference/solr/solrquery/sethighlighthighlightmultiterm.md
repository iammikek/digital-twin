<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/sethighlighthighlightmultiterm.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setHighlightHighlightMultiTerm

Use SpanScorer to highlight phrase terms

# Description

    SolrQuery SolrQuery::setHighlightHighlightMultiTerm(bool $flag)

Use SpanScorer to highlight phrase terms only when they appear within the query phrase in the document.

# Parameters

`flag`  
Whether or not to use SpanScorer to highlight phrase terms only when they appear within the query phrase in the document.

# Return Values

Returns the current SolrQuery object, if the return value is used.
