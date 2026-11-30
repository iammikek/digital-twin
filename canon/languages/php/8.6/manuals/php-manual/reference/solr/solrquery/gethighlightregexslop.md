<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/gethighlightregexslop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::getHighlightRegexSlop

Returns the deviation factor from the ideal fragment size

# Description

    float SolrQuery::getHighlightRegexSlop()

Returns the factor by which the regex fragmenter can deviate from the ideal fragment size to accommodate the regular expression

# Parameters

# Return Values

Returns a `float` on success and `null` if not set.
