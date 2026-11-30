<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/sethighlightusephrasehighlighter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setHighlightUsePhraseHighlighter

Whether to highlight phrase terms only when they appear within the query phrase

# Description

    SolrQuery SolrQuery::setHighlightUsePhraseHighlighter(bool $flag)

Sets whether or not to use SpanScorer to highlight phrase terms only when they appear within the query phrase in the document

# Parameters

`value`  
Whether or not to use SpanScorer to highlight phrase terms only when they appear within the query phrase in the document

# Return Values

Returns the current SolrQuery object, if the return value is used.
