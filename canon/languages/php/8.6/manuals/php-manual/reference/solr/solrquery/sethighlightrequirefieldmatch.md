<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/sethighlightrequirefieldmatch.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setHighlightRequireFieldMatch

Require field matching during highlighting

# Description

    SolrQuery SolrQuery::setHighlightRequireFieldMatch(bool $flag)

If `true`, then a field will only be highlighted if the query matched in this particular field.

This will only work if SolrQuery::setHighlightUsePhraseHighlighter() was set to `true`

# Parameters

`flag`  
`true` or `false`

# Return Values

Returns the current SolrQuery object, if the return value is used.
