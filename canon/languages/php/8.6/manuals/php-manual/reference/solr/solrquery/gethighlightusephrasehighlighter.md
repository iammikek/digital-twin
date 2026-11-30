<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/gethighlightusephrasehighlighter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::getHighlightUsePhraseHighlighter

Returns the state of the hl.usePhraseHighlighter parameter

# Description

    bool SolrQuery::getHighlightUsePhraseHighlighter()

Returns whether or not to use SpanScorer to highlight phrase terms only when they appear within the query phrase in the document.

# Parameters

# Return Values

Returns a boolean on success and `null` if not set.
