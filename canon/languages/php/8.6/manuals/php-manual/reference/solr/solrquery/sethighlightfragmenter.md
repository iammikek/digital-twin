<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/sethighlightfragmenter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setHighlightFragmenter

Sets a text snippet generator for highlighted text

# Description

    SolrQuery SolrQuery::setHighlightFragmenter(string $fragmenter, [string $field_override])

Specify a text snippet generator for highlighted text.

# Parameters

`fragmenter`  
The standard fragmenter is gap. Another option is regex, which tries to create fragments that resembles a certain regular expression

`field_override`  
The name of the field.

# Return Values

Returns the current SolrQuery object, if the return value is used.
