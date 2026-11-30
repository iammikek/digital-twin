<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/sethighlight.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setHighlight

Enables or disables highlighting

# Description

    SolrQuery SolrQuery::setHighlight(bool $flag)

Setting it to `true` enables highlighted snippets to be generated in the query response.

Setting it to `false` disables highlighting

# Parameters

`flag`  
Enable or disable highlighting

# Return Values

Returns the current SolrQuery object, if the return value is used.
